# frontline.gui.impl.lobby.tooltips.level_reserves_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.tooltips.level_reserves_tooltip
- **Objects:** 114
- **Updated:** 2026-12-02 10:59:15

## Objects

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/tooltips/level_reserves_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IEpicBattleMetaGameController", 
    "LevelReservesTooltip", 
    "LevelReservesTooltipModel", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController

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

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LevelReservesTooltip__epicController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getHasOptionalReserves", 
    "getLevels", 
    "getLevelsType", 
    "setHasOptionalReserves", 
    "setLevels"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getHasOptionalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevelsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setHasOptionalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltip.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setHasOptionalReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevelsType (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.setLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.LevelReservesTooltipModel.getHasOptionalReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.tooltips.level_reserves_tooltip.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)