# web.web_client_api.frontline

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.frontline
- **Objects:** 86
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.frontline

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/frontline/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FrontLineWebApi", 
    "IEpicBattleMetaGameController", 
    "W2CSchema", 
    "absolute_import", 
    "dependency", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.FrontLineWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontLineWebApi__epicController", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "getHandlers", 
    "handleGetCalendarInfo", 
    "handleGetPlayerDiscount", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.FrontLineWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.frontline.FrontLineWebApi.handleGetCalendarInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.FrontLineWebApi.handleGetPlayerDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.FrontLineWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.frontline.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.frontline.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### web.web_client_api.frontline.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.frontline.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.frontline.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.frontline.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.frontline.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.frontline.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.frontline.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.frontline.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.frontline.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.frontline.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.frontline.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.frontline - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.frontline.FrontLineWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.frontline.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.frontline.FrontLineWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.frontline.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.frontline.FrontLineWebApi.handleGetPlayerDiscount (Runtime class dictionary)
- web.web_client_api.frontline.FrontLineWebApi - **DECLARES_METHOD** -> web.web_client_api.frontline.FrontLineWebApi.handleGetCalendarInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> web.web_client_api.frontline.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.frontline.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.frontline.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)