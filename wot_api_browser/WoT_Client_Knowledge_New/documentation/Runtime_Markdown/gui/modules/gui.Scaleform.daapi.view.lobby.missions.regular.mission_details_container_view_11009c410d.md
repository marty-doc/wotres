# gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view
- **Objects:** 121
- **Updated:** 2026-12-02 11:01:38

## Objects

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/mission_details_container_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BATTLE_ROYALE_GROUPS_ID", 
    "EVENT_BUS_SCOPE", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "LobbySubView", 
    "MissionDetailsContainerView", 
    "MissionDetailsContainerViewMeta", 
    "QUESTS_ALIASES", 
    "absolute_import", 
    "dependency", 
    "events", 
    "getGroupPackerByContextID", 
    "isDailyQuest", 
    "isPremium", 
    "missions_helper", 
    "parseComplexToken", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.BATTLE_ROYALE_GROUPS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleroyale_group

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_MissionDetailsContainerView__battleRoyaleController", 
    "_MissionDetailsContainerView__getQuests", 
    "_MissionDetailsContainerView__handleDetailsClose", 
    "_MissionDetailsContainerView__isQuestInvalid", 
    "_MissionDetailsContainerView__setData", 
    "_MissionDetailsContainerView__showDQInMissionsTab", 
    "_dispose", 
    "_invalidate", 
    "_populate", 
    "closeView", 
    "eventsCache", 
    "onChangePage", 
    "onTokenBuyClick", 
    "requestMissionData", 
    "setShowDQInMissionsTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__handleDetailsClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__isQuestInvalid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onChangePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onTokenBuyClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId, questId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.requestMissionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.setShowDQInMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onTokenBuyClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta.onTokenBuyClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId, questId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.QUESTS_ALIASES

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

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.getGroupPackerByContextID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (contextID, proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.parseComplexToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__isQuestInvalid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__handleDetailsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onTokenBuyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.setShowDQInMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._MissionDetailsContainerView__setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.onChangePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerView.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.regular.mission_details_container_view.MissionDetailsContainerViewMeta.onTokenBuyClick (Runtime class dictionary)