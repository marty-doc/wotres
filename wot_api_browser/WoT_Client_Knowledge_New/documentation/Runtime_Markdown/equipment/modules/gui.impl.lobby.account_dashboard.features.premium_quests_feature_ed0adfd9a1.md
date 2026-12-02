# gui.impl.lobby.account_dashboard.features.premium_quests_feature

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.features.premium_quests_feature
- **Objects:** 157
- **Updated:** 2026-12-02 11:10:24

## Objects

### gui.impl.lobby.account_dashboard.features.premium_quests_feature

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/features/premium_quests_feature.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DailyTabs", 
    "Event", 
    "FeatureItem", 
    "IEventsCache", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "PREMIUM_TYPE", 
    "PremQuestsController", 
    "PremiumConfigs", 
    "PremiumQuestsFeature", 
    "PremiumQuestsModel", 
    "dependency", 
    "isPremiumQuestsEnable", 
    "premMissionsSortFunc", 
    "replaceNoneKwargsModel", 
    "showDailyQuests"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.DailyTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.fill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases, Vehicles

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "eventsCache", 
    "finalize", 
    "gameSession", 
    "getCompletedQuestsCount", 
    "initialise", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.getCompletedQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.initialise

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumConfigs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_PREMIUM", 
    "_PremiumQuestsFeature__onPremiumChange", 
    "_PremiumQuestsFeature__onServerSettingsChange", 
    "_PremiumQuestsFeature__updateModel", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "finalize", 
    "initialize", 
    "onClick"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissionsCount", 
    "getIsEnabled", 
    "onClick", 
    "setCompletedMissionsCount", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getCompletedMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setCompletedMissionsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.premMissionsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

## Relationships

- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **INHERITS** -> gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.getCompletedQuestsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.initialise (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getCompletedMissionsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setCompletedMissionsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event.clear (Runtime class dictionary)