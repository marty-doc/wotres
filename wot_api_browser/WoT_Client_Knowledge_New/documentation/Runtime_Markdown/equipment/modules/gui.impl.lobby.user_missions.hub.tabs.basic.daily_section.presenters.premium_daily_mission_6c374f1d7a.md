# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter
- **Objects:** 146
- **Updated:** 2026-12-02 11:13:54

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/daily_section/presenters/premium_daily_missions_block_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseMissionsBlockPresenter", 
    "IEventsCache", 
    "IGameSessionController", 
    "ILobbyContext", 
    "PremMissionsSortKey", 
    "PremiumConfigs", 
    "PremiumDailyMissionModel", 
    "PremiumDailyMissionsBlockModel", 
    "PremiumDailyMissionsBlockPresenter", 
    "absolute_import", 
    "dependency", 
    "getBuyPremiumUrl", 
    "isPremiumPlusAccount", 
    "isPremiumQuestsEnable", 
    "markQuestProgressAsViewed", 
    "needToUpdateQuestsInModelByIds", 
    "showShop", 
    "visitEventsGUI"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_disableCompletedQuestAnimation", 
    "_fillMissionModel", 
    "_onLeaveTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, Animation, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mm, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController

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

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey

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

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumConfigs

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

**Additional Topics:** Resources and Configuration, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsLocked", 
    "setIsLocked"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.getIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.setIsLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsAvailable", 
    "getMissionsList", 
    "getMissionsListType", 
    "onPurchasePremium", 
    "setIsAvailable", 
    "setMissionsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setMissionsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateModel", 
    "eventsCache", 
    "gameSession", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, User Interface

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.getBuyPremiumUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.isPremiumPlusAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.isPremiumQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.markQuestProgressAsViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Resources and Configuration, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.needToUpdateQuestsInModelByIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questIdsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.visitEventsGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Resources and Configuration

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.BaseMissionsBlockPresenter._fillMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumConfigs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremMissionsSortKey._cmp (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getIsAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.getMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setMissionsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.PremiumDailyMissionsBlockModel.setIsAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.premium_daily_missions_block_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)