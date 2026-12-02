# frontline.gui.prb_control.entities.epic.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.pre_queue.scheduler
- **Objects:** 127
- **Updated:** 2026-12-02 10:59:16

## Objects

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseScheduler", 
    "EpicMetaScheduler", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "LeavePreQueueCtx", 
    "PrimeTimeStatus", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EpicMetaScheduler__checkEpicIsEnabled", 
    "_EpicMetaScheduler__doLeave", 
    "_EpicMetaScheduler__epicController", 
    "_EpicMetaScheduler__lobbyContext", 
    "_EpicMetaScheduler__onEpicSettingsUpdated", 
    "_EpicMetaScheduler__onPrimeTimeUpdated", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__checkEpicIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__onEpicSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Resources and Configuration, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__onPrimeTimeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController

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

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Timers and Scheduling, Battle Logic, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### frontline.gui.prb_control.entities.epic.pre_queue.scheduler.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

## Relationships

- frontline.gui.prb_control.entities.epic.pre_queue.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__onEpicSettingsUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__onPrimeTimeUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__doLeave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.EpicMetaScheduler._EpicMetaScheduler__checkEpicIsEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.BaseScheduler.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.pre_queue.scheduler.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.pre_queue.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)