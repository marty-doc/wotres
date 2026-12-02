# gui.Scaleform.daapi.view.lobby.missions.missions_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.missions_helper
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:35

## Objects

### gui.Scaleform.daapi.view.lobby.missions.missions_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/missions_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 151, 
  "attribute_names": [
    "AWARDS_PER_SINGLE_PAGE", 
    "AWARDS_SIZES", 
    "AccountRequirementsFormatter", 
    "AwardSheetPresenter", 
    "AwardsWindowComposer", 
    "BATTLE_ROYALE_GROUPS_ID", 
    "BG_STATES", 
    "CARD_AWARDS_BIG_COUNT", 
    "CARD_AWARDS_COUNT", 
    "CARD_AWARDS_EPIC_COUNT", 
    "CurtailingAwardsComposer", 
    "DECORATION_SIZES", 
    "DETAILED_CARD_AWARDS_COUNT", 
    "DISCARDABLE_OPERATIONS_IDS", 
    "DetailedCardAwardComposer", 
    "EPIC_AWARD_SIZE", 
    "EPIC_BATTLE_GROUPS_ID", 
    "GROUP_TYPE", 
    "HIDE_DONE", 
    "HIDE_UNAVAILABLE", 
    "IBattleRoyaleController", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "LOG_WARNING", 
    "MAX_BONUS_LIMIT", 
    "MENU", 
    "MISSIONS_STATES", 
    "MissionsPreBattleConditionsFormatter", 
    "PAUSABLE_OPERATIONS_IDS", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PERSONAL_MISSIONS_BUTTONS", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PMActivateSeason", 
    "PMOperationSelect", 
    "PMQuestSelect", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PersonalMission", 
    "PersonalMissionsAwardComposer", 
    "PostponedOperationState", 
    "QUESTS", 
    "QuestInfoModel", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "SimpleBonus", 
    "SystemMessages", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TQAccountRequirementsFormatter", 
    "_BattleRoyaleDailyMissionInfo", 
    "_BattleRoyaleDetailedMissionInfo", 
    "_DetailedMissionInfo", 
    "_DetailedPersonalMissionInfo", 
    "_DetailedPrivateMissionInfo", 
    "_DetailedTokenMissionInfo", 
    "_EpicBattleDailyMissionInfo", 
    "_EpicBattleDetailedMissionInfo", 
    "_EventDailyDetailedMissionInfo", 
    "_EventDailyMissionInfo", 
    "_MissionInfo", 
    "_PremiumDetailedMissionInfo", 
    "_PremiumMissionInfo", 
    "_PrivateMissionInfo", 
    "_RankedDetailedMissionInfo", 
    "_RankedMissionInfo", 
    "_TokenMissionInfo", 
    "_accountReqsFormatter", 
    "_awardsWindowBonusFormatter", 
    "_cardAwardsFormatter", 
    "_cardCondFormatter", 
    "_cardTokenConditionFormatter", 
    "_detailedCardAwardsFormatter", 
    "_detailedCardCondFormatter", 
    "_detailedCardTokenConditionFormatter", 
    "_epicAwardsWindowBonusFormatter", 
    "_getClockIconTag", 
    "_getDailyLimitedStatusKey", 
    "_getNotAvailableIconTag", 
    "_getWeeklyLimitedStatusKey", 
    "_isPremiumEnabled", 
    "_ms", 
    "_personalMissionsAwardsFormatter", 
    "_preBattleConditionFormatter", 
    "_tqAccountReqsFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "cards_formatters", 
    "collectModeHiddenVehiclesCriteria", 
    "constants", 
    "dependency", 
    "first", 
    "formatters", 
    "getAwardsWindowBonuses", 
    "getBonusLimitTooltip", 
    "getCardAwardsFormatter", 
    "getChainVehTypeAndLevelRestrictions", 
    "getCompletetBonusLimitTooltip", 
    "getCompletetBonusLimitValueTooltip", 
    "getDetailedCardAwardsFormatter", 
    "getDetailedMissionData", 
    "getDisabledRequirementTooltip", 
    "getEpicAwardFormatter", 
    "getEpicAwardsWindowBonuses", 
    "getHtmlAwardSheetIcon", 
    "getInvalidTimeIntervalsTooltip", 
    "getMapRegionTooltipData", 
    "getMissionAwardsFormatter", 
    "getMissionInfoData", 
    "getMissionsDefaultAwardFormatter", 
    "getOperations", 
    "getPersonalBonusLimitDailyTooltip", 
    "getPersonalBonusLimitWeeklyTooltip", 
    "getPersonalMissionAwardsFormatter", 
    "getPersonalReqularTooltip", 
    "getPostponedOperationState", 
    "getScheduleLabel", 
    "getStartedBranches", 
    "getSuitableVehicles", 
    "i18n", 
    "icons", 
    "int2roman", 
    "isBranchesStarted", 
    "isMarathon", 
    "isPremium", 
    "isRankedQuestID", 
    "isSuitableBranchForPawn", 
    "lrange", 
    "makeTooltip", 
    "namedtuple", 
    "operator", 
    "processOperation", 
    "processPMOperation", 
    "switchCampaign", 
    "text_styles", 
    "time", 
    "time_formatters", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.AWARDS_PER_SINGLE_PAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getShortBonusesData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.BG_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLETED", 
    "DEFAULT", 
    "DISABLED", 
    "IN_PROGRESS", 
    "MARATHON", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.EPIC_AWARD_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

s360x270

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.EPIC_BATTLE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontline_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.MAX_BONUS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PMOperationSelect__eventsCache", 
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.quests._PMRequest"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._getMessagePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PostponedOperationState(state, postponeTime)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "postponeTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PostponedOperationState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PostponedOperationState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState.postponeTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getActiveDateTimeString", 
    "_getCompleteDailyStatus", 
    "_getCompleteKey", 
    "_getCompleteWeeklyKey", 
    "_getCompleteWeeklyStatus", 
    "_getDailyResetStatus", 
    "_getWeeklyResetStatus", 
    "getTimerMsg"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteDailyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteWeeklyKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteWeeklyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getDailyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getWeeklyResetStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetLabelKey, labeFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getGroupFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter._getGroupFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_controller", 
    "_getCompleteDailyStatus", 
    "_getCompleteStatusTooltipHeader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._controller

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._getCompleteDailyStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completeKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._getCompleteStatusTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBackGround", 
    "_getCompleteStatusFields", 
    "_getConditions", 
    "_getRegularStatusFields", 
    "_getStatusFields", 
    "_getUIDecoration", 
    "_getUnavailableStatusFields", 
    "getDateLabel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getBackGround

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getCompleteStatusFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLimited, bonusCount, bonusLimit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getRegularStatusFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLimited, bonusCount, bonusLimit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getStatusFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAvailable, errorMsg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getUIDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getUnavailableStatusFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorMsg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo.getDateLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._getClockIconTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._getWeeklyLimitedStatusKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isWeekly)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._personalMissionsAwardsFormatter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_QuestsBonusComposer__bonusFormatter", 
      "type": "gui.server_events.awards_formatters.AwardsPacker"
    }, 
    {
      "name": "_displayedAwardsCount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_displayedRewardsCount", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PersonalMissionsAwardComposer"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper._tqAccountReqsFormatter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ConditionsFormatter__formatters", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter"
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getCompletetBonusLimitValueTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getDetailedCardAwardsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getPersonalBonusLimitWeeklyTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusCount, bonusLimit, maxCompleteCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getPostponedOperationState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getStartedBranches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.isBranchesStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*branches)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.isSuitableBranchForPawn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.missions_helper.switchCampaign

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.BG_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getBackGround (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getUIDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumDetailedMissionInfo.getDateLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **INHERITS** -> gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteDailyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getWeeklyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteWeeklyKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getDailyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getCompleteWeeklyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QuestInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardsWindowComposer._getShortBonusesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect - **INHERITS** -> gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._getMessagePrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMOperationSelect._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PersonalMissionsAwardComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.server_events.cond_formatters.requirements.TQAccountRequirementsFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState.postponeTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PostponedOperationState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._getCompleteDailyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._getCompleteStatusTooltipHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo._controller (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter - **INHERITS** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.TQAccountRequirementsFormatter._getGroupFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo._getPersonalDailyStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo._getPersonalWeeklyStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo._getUpdatedByTokenStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardTokenConditionFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.DetailedCardAwardComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo._getCompleteKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo._controller (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo.getVehicleRequirementsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo._DetailedTokenMissionInfo__getTokensCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo._getAccountRequirements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedTokenMissionInfo._getMainConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.DetailedCardBattleConditionsFormatters (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo._getDailyResetStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.formattedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.updateContext (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus._format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getContext (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.formatValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS_BUTTONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo._RankedMissionInfo__getRankedUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedMissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AwardSheetPresenter.Size (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardTokenConditionFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer.getReturnTokensQuestBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer._packBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMissionsAwardComposer.getPawnedQuestBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo.getAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getFullCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo.getAwardScreenConditionsFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getBranchNotStartedStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getProgressStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getNoVehicleStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getBranchIsInactiveStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getChainVehTypeAndLevelRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getUnlockedStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__isPawnAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getPauseBtnIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getUIDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getAddBottomInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getQuestCompletionStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getRetryBtnTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getBackGround (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getDisabledStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo.getVehicleRequirementsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getHoldAwardSheetBtnTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getRetryBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPersonalMissionInfo._DetailedPersonalMissionInfo__getAddBottomLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect - **INHERITS** -> gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect._removeFromSameChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect._getMessagePrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMQuestSelect._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getUIDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._DetailedMissionInfo__getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getCompletedDateLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getActiveTimeDateLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getMainConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getPrebattleConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getAccountRequirements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo._getWeeklyCompletedDateLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo.getVehicleRequirementsCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.server_events.cond_formatters.requirements.AccountRequirementsFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo._getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo._RankedDetailedMissionInfo__getDateLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._RankedDetailedMissionInfo._RankedDetailedMissionInfo__getSeasonEndLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **INHERITS** -> gui.server_events.events_helpers.QuestInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getEventTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._substituteBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getUIDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._isLimited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getCompleteStatusTooltipHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getMainConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getMissionDurationTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getEventID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getDailyResetStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo.getSubstituteBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getBackGround (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getWeeklyResetStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo._getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo._getUIDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo._getCompleteStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PremiumMissionInfo._getUnavailableStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EpicBattleDailyMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.MissionsPreBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.DetailedCardAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.DetailedCardAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.DetailedCardAwardComposer.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyDetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDetailedMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.GROUP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._EventDailyMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo._getCompleteKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._BattleRoyaleDailyMissionInfo._controller (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._TokenMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._MissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._TokenMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._TokenMissionInfo._getMainConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._PrivateMissionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo._getPersonalDailyStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo._getRegularStatusFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper._DetailedPrivateMissionInfo._getPersonalWeeklyStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isOnPause (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission._TankmanBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getOperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isFinal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getInternalID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getPMType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.canBePawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.hasProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getUserType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter._packConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter._getGroupFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter._packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter._processRequirements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.AccountRequirementsFormatter._getFormattedField (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **IMPORTS** -> gui.server_events.personal_progress.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.DECORATION_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.AwardsWindowComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason - **INHERITS** -> gui.shared.gui_items.processors.quests._PMRequest (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason._getMessagePrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper.PMActivateSeason._errorHandler (Runtime class dictionary)