# gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:21

## Objects

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/user_missions/missions_group_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 101, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BATTLE_ROYALE_GROUPS_ID", 
    "BUTTON_LINKAGES", 
    "DECORATION_SIZES", 
    "DEFAULTS_GROUPS", 
    "EPIC_BATTLE_GROUPS_ID", 
    "EVENT_TYPE", 
    "ElenGroupsBuilder", 
    "Event", 
    "EventHeader", 
    "EventInfo", 
    "EventManager", 
    "GroupedEventsBlocksBuilder", 
    "GuiGroupBlockID", 
    "IBattleRoyaleController", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "MAPS_TRAINING_GROUPS_ID", 
    "MENU", 
    "MOTIVATION_QUESTS", 
    "MarathonAwardComposer", 
    "MarathonsDumbBuilder", 
    "MissionsGroupsBuilder", 
    "OrderedDict", 
    "PREMIUM_TYPE", 
    "PremMissionsSortKey", 
    "QUESTS", 
    "QUESTS_ALIASES", 
    "QuestsGroupsBuilder", 
    "R", 
    "RANKED_DAILY_GROUP_ID", 
    "RANKED_PLATFORM_GROUP_ID", 
    "RES_ICONS", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TokensMarathonFormatter", 
    "VehicleGroupBuilder", 
    "_BIG_TOKENS_TRESHOLD", 
    "_CollapsableEventsBlockInfo", 
    "_ElenBlockInfo", 
    "_EventsBlockBuilder", 
    "_EventsBlockData", 
    "_EventsBlockInfo", 
    "_GroupedEventsBlockInfo", 
    "_GroupedQuestsBlockInfo", 
    "_MAIN_QUEST_AWARDS_COUNT", 
    "_MapsTrainingGroupedQuestsBlockInfo", 
    "_MissionsGroupQuestsBlockInfo", 
    "_MotiveQuestsBlockInfo", 
    "_PremiumGroupedQuestsBlockInfo", 
    "_UngroupedQuestsBlockInfo", 
    "_VehicleQuestsBlockInfo", 
    "_getMissionsCountLabel", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "awardsFormatters", 
    "backport", 
    "collectQuestsGroupSortingFuncs", 
    "collectSpecialQuestsCheckers", 
    "defaultdict", 
    "dependency", 
    "events_helpers", 
    "expandGroup", 
    "g_currentVehicle", 
    "getDailyBattleRoyaleGroup", 
    "getDailyEpicGroup", 
    "getGroupPackerByContextID", 
    "getLanguageCode", 
    "getMissionInfoData", 
    "getPremiumGroup", 
    "getRankedDailyGroup", 
    "getRankedPlatformGroup", 
    "isBattleMattersQuestID", 
    "isGroupMinimized", 
    "isPremium", 
    "isPremiumQuestsEnable", 
    "lfilter", 
    "locale", 
    "logging", 
    "makeImageTag", 
    "missionsSortFunc", 
    "namedtuple", 
    "settings", 
    "sortQuestsByProgressionPointBonus", 
    "text_styles", 
    "time", 
    "time_utils", 
    "tokenMarathonsCondFormatter", 
    "typing", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.BUTTON_LINKAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.DECORATION_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BONUS", 
    "CARDS", 
    "DAILY", 
    "DETAILS", 
    "DISCOUNT", 
    "MARATHON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.DEFAULTS_GROUPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FOR_CURRENT_VEHICLE", 
    "MARATHON_QUESTS", 
    "MOTIVE_QUESTS", 
    "PREMIUM_QUESTS", 
    "REGULAR_GROUPED_QUESTS", 
    "UNGROUPED_ACTIONS", 
    "UNGROUPED_QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EPIC_BATTLE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

frontline_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cantJoinReason", 
    "getInfo", 
    "getParticipateInfo", 
    "getTimerInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getParticipateInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getTimerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MAPS_TRAINING_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MTBattleQuestsGroup

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "AWARDS_PER_LINE_COUNT", 
    "_packBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "item"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RANKED_DAILY_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_daily

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RANKED_PLATFORM_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_platform

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._BIG_TOKENS_TRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_findEvents", 
    "_getBodyData", 
    "_getHeaderData", 
    "_getVO", 
    "blockType", 
    "buildEventsBlockData", 
    "getEventsBlockID", 
    "getTitleBlock"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getBodyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.buildEventsBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.getEventsBlockID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_findEvents", 
    "_getAdvancePriority", 
    "_getBodyData", 
    "_getGuiBlockPriority", 
    "_getGuiLinkages", 
    "_getHeaderData", 
    "_getMainQuest", 
    "_getVO", 
    "blockType", 
    "buildEventsBlockData", 
    "clear", 
    "findEvents", 
    "getBlockAdvisableEvents", 
    "getEventsBlockID", 
    "getSortPriority", 
    "getSuitableEvents", 
    "invalidate", 
    "markVisited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getAdvancePriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getBodyData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getGuiBlockPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getGuiLinkages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getMainQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.buildEventsBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getBlockAdvisableEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getEventsBlockID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getSuitableEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_GroupedQuestsBlockInfo__battleRoyaleController", 
    "_findEvents", 
    "_getDescrBlock", 
    "blockType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo._getDescrBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_findEvents", 
    "_getDescrBlock", 
    "_getHeaderData", 
    "_getMainQuest", 
    "blockType", 
    "clear"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getDescrBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getMainQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_findEvents", 
    "_getDescrBlock", 
    "_getHeaderData", 
    "blockType", 
    "buildEventsBlockData", 
    "getEventsBlockID", 
    "getTitle", 
    "getTitleBlock"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._getDescrBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.buildEventsBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getEventsBlockID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_findEvents", 
    "_getDescrBlock", 
    "_getHeaderData", 
    "blockType", 
    "buildEventsBlockData", 
    "getDetailedTitle", 
    "getEventsBlockID", 
    "getTitle", 
    "getTitleBlock"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._getDescrBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.buildEventsBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents, filterFunc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getDetailedTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getEventsBlockID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_VehicleQuestsBlockInfo__applyFilter", 
    "_findEvents", 
    "_getHeaderData", 
    "getEventsBlockID", 
    "getTitle", 
    "getTitleBlock"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._VehicleQuestsBlockInfo__applyFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._findEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getEventsBlockID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getTitleBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._getMissionsCountLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (completed, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.collectQuestsGroupSortingFuncs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.collectSpecialQuestsCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.expandGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, isExpanded)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getDailyBattleRoyaleGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getGroupPackerByContextID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (contextID, proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getPremiumGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getRankedDailyGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.getRankedPlatformGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.isGroupMinimized

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.makeImageTag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.tokenMarathonsCondFormatter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [], 
  "class": "gui.server_events.cond_formatters.tokens.TokensMarathonFormatter"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.server_events.cond_formatters.tokens.TokensMarathonFormatter (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> locale (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.buildEventsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo.getTitleBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._ElenBlockInfo._getBodyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.BUTTON_LINKAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getDetailedTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.buildEventsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo.getTitleBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._UngroupedQuestsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.DEFAULTS_GROUPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getMainQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MissionsGroupQuestsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._VehicleQuestsBlockInfo__applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._VehicleQuestsBlockInfo.getTitleBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.DECORATION_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.buildEventsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo.getTitleBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MotiveQuestsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getGuiBlockPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getAdvancePriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getGuiLinkages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getMainQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getBlockAdvisableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.buildEventsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo._getBodyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getSuitableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockInfo.getSortPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonAwardComposer._packBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getTimerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getParticipateInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventHeader.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GuiGroupBlockID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GuiGroupBlockID - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GuiGroupBlockID.getBlockPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MOTIVATION_QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> gui.server_events.events_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MapsTrainingGroupedQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MapsTrainingGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._MapsTrainingGroupedQuestsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder._getEventsGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder._getDefaultBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder._createGroupedEventsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QuestsGroupsBuilder.invalidateBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedQuestsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo._PremiumGroupedQuestsBlockInfo__isPremiumEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo.findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo._getBodyData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._PremiumGroupedQuestsBlockInfo._PremiumGroupedQuestsBlockInfo__getDailyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonsDumbBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonsDumbBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonsDumbBuilder._getEventsGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonsDumbBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MarathonsDumbBuilder._createGroupedEventsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData.blockData (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData.totalCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockData.filteredCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._CollapsableEventsBlockInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.getEventsBlockID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo._findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.findEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo._getAdvancePriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.buildEventsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.getTitleBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._GroupedEventsBlockInfo._getDescrBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MissionsGroupsBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MissionsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MissionsGroupsBuilder._getEventsGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MissionsGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MissionsGroupsBuilder._createGroupedEventsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder._VehicleGroupBuilder__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.VehicleGroupBuilder._getDefaultBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder._EventsBlockBuilder__getBlocksInfos (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder._EventsBlockBuilder__initDefaultBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.invalidateBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.getBlocksAdvisableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.getBlocksData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder._EventsBlockBuilder__clearDefaultBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder._getDefaultBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder.getSuitableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getServerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo._EventInfo__getConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getConditionInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo._EventInfo__getTaskIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.isRegistration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getTaskInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getTopInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getStatusData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo.getAwardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventInfo._EventInfo__getPrimeTimesTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.TokensMarathonFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.TokensMarathonFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.TokensMarathonFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ElenGroupsBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ElenGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ElenGroupsBuilder.invalidateBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ElenGroupsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ElenGroupsBuilder.setEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.EventManager.register (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.MarathonAwardComposer (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers._EventsBlockBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder._createGroupedEventsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder._getEventsGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.GroupedEventsBlocksBuilder.invalidateBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.Event - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.Event.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)