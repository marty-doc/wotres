# gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:38

## Objects

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "AwardSheetPresenter", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "ISettingsCore", 
    "LoadViewEvent", 
    "LobbySubView", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PERSONAL_MISSIONS_BUTTONS", 
    "PERSONAL_MISSIONS_CAMPAIGNS_1_2_SPACE", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PersonalMission", 
    "PersonalMissionsEvent", 
    "PersonalMissionsNavigation", 
    "PersonalMissionsPage", 
    "PersonalMissionsPageMeta", 
    "R", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "SOUNDS", 
    "SystemMessages", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "_BranchState", 
    "_ChainState", 
    "_PTF", 
    "_UI_CHAINS_LEN", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "findFirst", 
    "first", 
    "getBranchByOperationId", 
    "getChainVehRequirements", 
    "getHtmlAwardSheetIcon", 
    "getSuitableVehicles", 
    "getTypeShortUserName", 
    "hidePersonalMissionDetails", 
    "icons", 
    "int2roman", 
    "isBranchesStarted", 
    "isSuitableBranchForPawn", 
    "lfilter", 
    "logging", 
    "missions_helper", 
    "namedtuple", 
    "operator", 
    "processOperation", 
    "quests", 
    "showHangar", 
    "showPersonalMissionAwards", 
    "showPersonalMissionCampaignSelectorWindow", 
    "showPersonalMissionDetails", 
    "switchCampaign", 
    "text_styles", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Size", 
    "_AwardSheetPresenter__navigation", 
    "getIcon", 
    "getPawnedIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.Size

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.getIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.getPawnedIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 78, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS_BUTTONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DETAILED_VIEW_BTN_STATES", 
    "DISCARD_BTN_ENABLED", 
    "DISCARD_BTN_VISIBLE", 
    "HOLD_AWARD_SHEET_BTN_ENABLED", 
    "HOLD_AWARD_SHEET_BTN_VISIBLE", 
    "NO_BUTTONS", 
    "OBTAIN_AWARD_BTN_VISIBLE", 
    "OPERATION_FOOTER_BTN_COMPLETE_USING_SHEETS", 
    "OPERATION_FOOTER_BTN_NONE", 
    "OPERATION_FOOTER_BTN_PROCEED_EXECUTION", 
    "OPERATION_FOOTER_BTN_RESUME_TO_CAMPAIGN", 
    "OPERATION_FOOTER_BTN_STATES", 
    "PAUSE_BTN_VISIBLE", 
    "RETRY_BTN_ENABLED", 
    "RETRY_BTN_VISIBLE", 
    "START_BTN_ENABLED", 
    "START_BTN_VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS_CAMPAIGNS_1_2_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ONE_BATTLE_OPERATIONS_IDS", 
    "_PersonalMission__campaignID", 
    "_PersonalMission__canBePawned", 
    "_PersonalMission__checkForFlags", 
    "_PersonalMission__checkForStates", 
    "_PersonalMission__conditionsConfig", 
    "_PersonalMission__conditionsProgress", 
    "_PersonalMission__disabled", 
    "_PersonalMission__hasRequiredVehicles", 
    "_PersonalMission__missionConditionState", 
    "_PersonalMission__pmType", 
    "_PersonalMission__pqProgress", 
    "_TankmanBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "areTokensPawned", 
    "canBePawned", 
    "canBeSelected", 
    "clearConditionState", 
    "getAddQuestID", 
    "getBonuses", 
    "getCampaignID", 
    "getChainID", 
    "getConditionsConfig", 
    "getConditionsProgress", 
    "getDummyHeaderType", 
    "getGeneralQuestID", 
    "getInternalID", 
    "getMainQuestID", 
    "getMajorTag", 
    "getOperationID", 
    "getPMType", 
    "getPawnCost", 
    "getQuestBranch", 
    "getQuestBranchName", 
    "getQuestClassifier", 
    "getShortUserName", 
    "getTankmanBonus", 
    "getUserAdvice", 
    "getUserDescription", 
    "getUserName", 
    "getUserType", 
    "getVehMaxLevel", 
    "getVehMinLevel", 
    "hasAdditionalConditions", 
    "hasCompletedAllMissionConditions", 
    "hasCompletedUniqueBattleConditions", 
    "hasProgress", 
    "hasRequiredVehicles", 
    "isAmongUsedQuestVehicle", 
    "isAvailable", 
    "isAvailableToPerform", 
    "isCompleted", 
    "isDisabled", 
    "isDone", 
    "isFinal", 
    "isFullCompleted", 
    "isInProgress", 
    "isInitial", 
    "isMainCompleted", 
    "isOnPause", 
    "isOneBattleQuest", 
    "isUnlocked", 
    "needToGetAddReward", 
    "needToGetAllReward", 
    "needToGetMainReward", 
    "needToGetReward", 
    "needToGetTankWoman", 
    "setCanBePawned", 
    "setDisabledState", 
    "setMissionConditionState", 
    "setRequiredVehiclesPresence", 
    "updatePqStateInBattle", 
    "updateProgress"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission._TankmanBonus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TankmanBonus(tankman, isMain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.areTokensPawned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getCampaignID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getMainQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getUserAdvice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasCompletedUniqueBattleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isOnPause

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.setDisabledState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.updatePqStateInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pqState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NEXT_QUEST_SELECTED", 
    "ON_AWARD_SCEEN_CLOSE", 
    "ON_AWARD_SCEEN_OPEN", 
    "ON_DETAILS_VIEW_CLOSE", 
    "ON_DETAILS_VIEW_OPEN", 
    "UPDATE_AWARD_SCREEN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_PersonalMissionsPage__PMCache", 
    "_PersonalMissionsPage__checkTutorState", 
    "_PersonalMissionsPage__collectSideBarData", 
    "_PersonalMissionsPage__eventsCache", 
    "_PersonalMissionsPage__getBranchState", 
    "_PersonalMissionsPage__getChainState", 
    "_PersonalMissionsPage__getLastQuest", 
    "_PersonalMissionsPage__getNoVehicleStatusLabel", 
    "_PersonalMissionsPage__getOperationTitle", 
    "_PersonalMissionsPage__getProgress", 
    "_PersonalMissionsPage__getSheetsBlockData", 
    "_PersonalMissionsPage__getTutorMultipleState", 
    "_PersonalMissionsPage__getTutorSingleState", 
    "_PersonalMissionsPage__initialize", 
    "_PersonalMissionsPage__navigateTo", 
    "_PersonalMissionsPage__onDetailsViewClose", 
    "_PersonalMissionsPage__onDetailsViewOpen", 
    "_PersonalMissionsPage__onQuestsUpdated", 
    "_PersonalMissionsPage__packUseFreeSheetsAwardTutorData", 
    "_PersonalMissionsPage__pawnMission", 
    "_PersonalMissionsPage__resetToIncomplete", 
    "_PersonalMissionsPage__settingsCore", 
    "_PersonalMissionsPage__showTutor", 
    "_PersonalMissionsPage__tryOpenMissionDetails", 
    "_PersonalMissionsPage__updateComponents", 
    "_PersonalMissionsPage__updateFooter", 
    "_PersonalMissionsPage__updateHeader", 
    "_PersonalMissionsPage__updateMapData", 
    "_PersonalMissionsPage__updateSideBar", 
    "_activateCampaign", 
    "_dispose", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_packFirstShowAwardTutorData", 
    "_populate", 
    "_selectInitialMissions", 
    "_switchCampaign", 
    "closeView", 
    "onBackBtnClick", 
    "onBarClick", 
    "onSkipTaskClick", 
    "onTutorialAcceptBtnClicked", 
    "showAwards", 
    "switchToAnotherOperation"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PersonalMissionsPageMeta.PersonalMissionsPageMeta", 
    "gui.server_events.personal_missions_navigation.PersonalMissionsNavigation"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__PMCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__checkTutorState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__collectSideBarData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getBranchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getChainState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pmQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getLastQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getNoVehicleStatusLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useIcon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getOperationTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pmQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getSheetsBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getTutorMultipleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getTutorSingleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__navigateTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onDetailsViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onDetailsViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onQuestsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__packUseFreeSheetsAwardTutorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasPawned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__pawnMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__resetToIncomplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__showTutor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__tryOpenMissionDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateFooter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateMapData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateSideBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._activateCampaign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._packFirstShowAwardTutorData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._selectInitialMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._switchCampaign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onBackBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onBarClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID, operationIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onSkipTaskClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, btnID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onTutorialAcceptBtnClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.showAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.switchToAnotherOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationId, chainId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "as_hideAwardSheetObtainedPopupS", 
    "as_initViewS", 
    "as_reInitViewS", 
    "as_setContentVisibleS", 
    "as_setHeaderDataS", 
    "as_setSelectedBranchIndexS", 
    "as_setStatusDataS", 
    "as_showAwardsPopoverForTutorS", 
    "as_showFirstAwardSheetObtainedPopupS", 
    "as_showFourAwardSheetsObtainedPopupS", 
    "as_updateSideBarDataS", 
    "closeView", 
    "onBackBtnClick", 
    "onBarClick", 
    "onSkipTaskClick", 
    "onTutorialAcceptBtnClicked", 
    "showAwards"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_hideAwardSheetObtainedPopupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_initViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pmType, chainsLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_reInitViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pmType, chainsLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setContentVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setHeaderDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setSelectedBranchIndexS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setStatusDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showAwardsPopoverForTutorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showFirstAwardSheetObtainedPopupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useAnim, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showFourAwardSheetsObtainedPopupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useAnim, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_updateSideBarDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onBackBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onBarClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID, operationIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onSkipTaskClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, btnID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onTutorialAcceptBtnClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.showAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.SOUNDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AMBIENT", 
    "AWARD_LIST_AWARD_WINDOW", 
    "AWARD_WINDOW", 
    "BRANCH_DEFAULT", 
    "BRANCH_SELECTED", 
    "CHAIN_NAV_CLICK", 
    "COMMON_SOUND_SPACE", 
    "FIRST_RUN_AWARD_APPEARANCE", 
    "FOUR_AWARD_LISTS_RECEIVED", 
    "FREE_AWARD_LIST_SPENT", 
    "MAX_MISSIONS_ZOOM", 
    "MIN_MISSIONS_ZOOM", 
    "MUSIC", 
    "ONE_AWARD_LIST_RECEIVED", 
    "ONE_AWARD_LIST_RECEIVED_CONFIRM", 
    "OPERATION_NAV_CLICK", 
    "OPERATION_NAV_CLICK_ANIMATION", 
    "REGION_CLICK", 
    "RTCP_DEBRIS_CONTROL", 
    "RTCP_MISSIONS_NUMBER", 
    "RTCP_MISSIONS_ZOOM", 
    "RTCP_MISSION_BRANCH", 
    "RTCP_OVERLAY", 
    "STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MISSIONS", 
    "TANK_AWARD_WINDOW", 
    "WOMAN_AWARD_WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_BranchState(notStartedYetNoVehicle, notStartedYet, isBranchActive, isFullCompleted)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isBranchActive", 
    "isFullCompleted", 
    "notStartedYet", 
    "notStartedYetNoVehicle"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _BranchState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _BranchState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.isBranchActive

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.isFullCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.notStartedYet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.notStartedYetNoVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ChainState(hasUnlocked, hasVehicle, isCompleted, isFullCompleted, questInProgress)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hasUnlocked", 
    "hasVehicle", 
    "isCompleted", 
    "isFullCompleted", 
    "questInProgress"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ChainState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ChainState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.hasUnlocked

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.hasVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.isCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.isFullCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.questInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._PTF

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._logger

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.getChainVehRequirements

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.getHtmlAwardSheetIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branch=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.getTypeShortUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.hidePersonalMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.isBranchesStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*branches)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.isSuitableBranchForPawn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.processOperation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.showPersonalMissionAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.showPersonalMissionCampaignSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.showPersonalMissionDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.switchCampaign

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS_BUTTONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onTutorialAcceptBtnClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_initViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onBackBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setContentVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showFirstAwardSheetObtainedPopupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showAwardsPopoverForTutorS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_showFourAwardSheetsObtainedPopupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setStatusDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onSkipTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_hideAwardSheetObtainedPopupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_updateSideBarDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.showAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_reInitViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.as_setSelectedBranchIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPageMeta.onBarClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.AwardSheetPresenter.Size (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._PTF - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.SOUNDS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **INHERITS** -> gui.Scaleform.daapi.view.meta.PersonalMissionsPageMeta.PersonalMissionsPageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **INHERITS** -> gui.server_events.personal_missions_navigation.PersonalMissionsNavigation (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onTutorialAcceptBtnClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._packFirstShowAwardTutorData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getSheetsBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__checkTutorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__pawnMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onSkipTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getTutorMultipleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.switchToAnotherOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateMapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.showAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__tryOpenMissionDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateFooter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onBarClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__resetToIncomplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__PMCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__updateSideBar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getOperationTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._selectInitialMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__collectSideBarData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getLastQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage.onBackBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._activateCampaign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__navigateTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getBranchState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onQuestsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onDetailsViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getNoVehicleStatusLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getChainState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getTutorSingleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__onDetailsViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._switchCampaign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__getProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__packUseFreeSheetsAwardTutorData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsPage._PersonalMissionsPage__showTutor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.missions.missions_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.isFullCompleted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.isBranchActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.notStartedYetNoVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._BranchState.notStartedYet (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.isCompleted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.hasUnlocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.isFullCompleted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.hasVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page._ChainState.questInProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isOnPause (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission._TankmanBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getOperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isFinal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getInternalID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getPMType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.canBePawned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getUserType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.getOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.getChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.setBranch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.getChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation._PersonalMissionsNavigation__setWWISEGlobal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.getOperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation._PersonalMissionsNavigation__onProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.setChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.getBranch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.PersonalMissionsNavigation.setOperationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page - **IMPORTS** -> gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_page.SFViewLoadParams.uiImpl (Runtime property descriptor)