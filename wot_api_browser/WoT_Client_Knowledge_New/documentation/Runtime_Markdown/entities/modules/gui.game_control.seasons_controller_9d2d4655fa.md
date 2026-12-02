# gui.game_control.seasons_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.seasons_controller
- **Objects:** 201
- **Updated:** 2026-12-02 11:05:30

## Objects

### gui.game_control.seasons_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/seasons_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "GameSeasonType", 
    "IEpicBattleMetaGameController", 
    "IEventBattlesController", 
    "IMapboxController", 
    "IRankedBattlesController", 
    "ISeasonsController", 
    "SeasonsController", 
    "SoftException", 
    "absolute_import", 
    "collectSeasonProviderHandler", 
    "dependency", 
    "registerSeasonProviderHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.seasons_controller.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.seasons_controller.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.seasons_controller.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.seasons_controller.IMapboxController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.seasons_controller.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.isSeasonActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.isSeasonCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.ISeasonsController.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.ISeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SeasonsController__getSeasonProviderChecked", 
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController._SeasonsController__getSeasonProviderChecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.isSeasonActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.isSeasonCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SeasonsController.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.seasons_controller.SeasonsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.seasons_controller.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.seasons_controller.collectSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.seasons_controller.registerSeasonProviderHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonType, seasonControllerHandler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_control.seasons_controller.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.isActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.seasons_controller.IMapboxController - **DECLARES_PROPERTY** -> gui.game_control.seasons_controller.IMapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.seasons_controller.SeasonsController - **INHERITS** -> skeletons.gui.game_control.ISeasonsController (Runtime class __bases__)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.isSeasonActive (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.hasAnySeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController.getSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.SeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.SeasonsController._SeasonsController__getSeasonProviderChecked (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEventBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.hasAnySeason (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.isSeasonActive (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.ISeasonsController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.ISeasonsController.getSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.seasons_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.seasons_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.seasons_controller.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.seasons_controller.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.seasons_controller.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.seasons_controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)