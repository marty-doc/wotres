# gui.server_events.finders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.finders
- **Objects:** 106
- **Updated:** 2026-12-02 11:16:16

## Objects

### gui.server_events.finders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/finders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "ADD_PERSONAL_MISSION_TOKEN", 
    "CHAMPION_BADGES_BY_BRANCH", 
    "CHAMPION_BADGE_AT_OPERATION_ID", 
    "FINAL_PERSONAL_MISSION_TOKEN", 
    "FINAL_PT_TOKEN_PREFIX", 
    "IEventsCache", 
    "MAIN_PERSONAL_MISSION_TOKEN", 
    "NO_AWARD_LIST_FINISHED_CAMPAIGN_TOKEN", 
    "NO_AWARD_LIST_FINISHED_QUEST", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "NO_AWARD_LIST_MILESTONE_QUEST_POSTFIX", 
    "NO_AWARD_LIST_MILESTONE_QUEST_PREFIX", 
    "NO_AWARD_LIST_OPERATION_FINISHED_HONOR_QUEST", 
    "NO_AWARD_LIST_OPERATION_REWARD_QUEST", 
    "NO_AWARD_LIST_PM_BASE_TOKEN", 
    "NO_AWARD_LIST_PM_REWARD_CLAIMED", 
    "NO_AWARD_LIST_QUEST_PREFIXES", 
    "NO_AWARD_LIST_QUEST_PREFIX_TEMPLATE", 
    "NO_AWARD_LIST_VEHICLE_DETAIL_TOKEN", 
    "OPERATIONS_TOKENS_PATTERNS", 
    "PERSONAL_MISSION_BADGES_TOKEN", 
    "PERSONAL_MISSION_COMPLETE_TOKEN", 
    "PERSONAL_MISSION_TOKEN", 
    "PM_BRANCH", 
    "PM_FINAL_TOKEN_QUEST_IDS_BY_OPERATION_ID", 
    "PM_NO_AWARD_LIST_QUESTS_PREFIX", 
    "PM_OPERATION_POINTS_TOKEN", 
    "PM_POINTS_POSTFIX", 
    "PM_POINTS_PREFIX", 
    "PM_POINTS_TOKEN", 
    "PT_TOKEN_PREFIX", 
    "addQuestTokenFinder", 
    "badgeBonusFinder", 
    "branchName", 
    "dependency", 
    "findFirst", 
    "first", 
    "getAdditionalTokenQuestIdByOperationId", 
    "getBranchByOperationId", 
    "getFinalTokenQuestIdByOperationId", 
    "getOperationCompleteToken", 
    "getPMNoAwardListMilestones", 
    "getPersonalMissionDataFromToken", 
    "getQuestByTokenAndBonus", 
    "getQuestsByToken", 
    "getQuestsByTokenAndBonus", 
    "isPMNoAwardListMilestone", 
    "isPMPoints", 
    "isPMQuestRegExp", 
    "mainQuestTokenFinder", 
    "multipleTokenFinder", 
    "operationCompletionBonusFinder", 
    "pmPointsTokenFinder", 
    "pmTokenDetector", 
    "re", 
    "tokenBonusFinder", 
    "tokenFinder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.ADD_PERSONAL_MISSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:final:s%s:t%s:add

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.FINAL_PERSONAL_MISSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pt_final_s%s_t%s

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.FINAL_PT_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pt_final_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.finders.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.finders.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.MAIN_PERSONAL_MISSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:final:s%s:t%s:main

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_FINISHED_CAMPAIGN_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:s%s:finished:honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_FINISHED_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s_campaign_finished_honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_HONOR_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.NO_AWARD_LIST_MILESTONE_QUEST_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

milestone

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_MILESTONE_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s_operation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_OPERATION_FINISHED_HONOR_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pt_final_s%s_t%s_honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.NO_AWARD_LIST_OPERATION_REWARD_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s_operation_%s_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.NO_AWARD_LIST_PM_BASE_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:s%s:t%s:finished:base

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.NO_AWARD_LIST_PM_REWARD_CLAIMED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:s%s:t%s:reward:claimed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.finders.NO_AWARD_LIST_QUEST_PREFIX_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.NO_AWARD_LIST_VEHICLE_DETAIL_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:s%s:t%s:vehElement

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.finders.PERSONAL_MISSION_BADGES_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:s%s:badges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.PERSONAL_MISSION_COMPLETE_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:final:s%s:t%s:complete

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.PERSONAL_MISSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:final:s%s:t%s

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.PM_BRANCH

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.PM_NO_AWARD_LIST_QUESTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.PM_OPERATION_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s:%s:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.PM_POINTS_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.PM_POINTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.PM_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.PT_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

token:pt:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.addQuestTokenFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.badgeBonusFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.branchName

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.getAdditionalTokenQuestIdByOperationId

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.getFinalTokenQuestIdByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.getOperationCompleteToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.getPMNoAwardListMilestones

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, branch, operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.getPersonalMissionDataFromToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.getQuestByTokenAndBonus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.getQuestsByToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, tokenFinder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.getQuestsByTokenAndBonus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.isPMNoAwardListMilestone

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.isPMPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.mainQuestTokenFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.multipleTokenFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.operationCompletionBonusFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.finders.pmPointsTokenFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.pmTokenDetector

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.tokenBonusFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.finders.tokenFinder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.finders.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.finders.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.finders.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.finders.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.finders.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.finders.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.start (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.finders.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.init (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.update (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.finders.IEventsCache - **DECLARES_METHOD** -> gui.server_events.finders.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.finders - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.finders - **IMPORTS** -> re (Runtime module namespace reference)
- gui.server_events.finders.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)