# gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab
- **Objects:** 207
- **Updated:** 2026-12-02 11:13:51

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BasicMissionsTab", 
    "BasicMissionsTabModel", 
    "CACHE_SYNC_REASON", 
    "DailyMissionsSectionPresenter", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMissionsWindgetPresenter", 
    "R", 
    "UpdateChildrenMixin", 
    "ViewComponent", 
    "WeeklyMissions", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getSuitableVehicles", 
    "isWeeklyQuestsEnable", 
    "listvalues", 
    "typing", 
    "umgConfigSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BasicMissionsTab__isCampaignActive", 
    "_BasicMissionsTab__isCampaignCompleted", 
    "_BasicMissionsTab__isCampaignEnabled", 
    "_BasicMissionsTab__isCampaignStarted", 
    "_BasicMissionsTab__isPMOperationDisabled", 
    "_BasicMissionsTab__onCacheSyncCompleted", 
    "_BasicMissionsTab__onConfigModelUpdated", 
    "_BasicMissionsTab__onInventoryCacheSyncCompleted", 
    "_BasicMissionsTab__onServerSettingsChanged", 
    "_BasicMissionsTab__onVehiclesInventorySyncCompleted", 
    "_BasicMissionsTab__updatePersonalMissionSection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "_updateDailyBlockStatus", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._updateDailyBlockStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsDailySectionAvailable", 
    "getIsPMSectionAvailable", 
    "getIsWeeklySectionAvailable", 
    "setIsDailySectionAvailable", 
    "setIsPMSectionAvailable", 
    "setIsWeeklySectionAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsDailySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsPMSectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsWeeklySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsDailySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsPMSectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsWeeklySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_DailyMissionsSectionPresenter__addRewardProgressChild", 
    "_DailyMissionsSectionPresenter__onServerSettingsChanged", 
    "_DailyMissionsSectionPresenter__onTabChange", 
    "_DailyMissionsSectionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ume)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_BRANCH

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PersonalMissionsWindgetPresenter__eventsCache", 
    "_PersonalMissionsWindgetPresenter__fillDetailProgress", 
    "_PersonalMissionsWindgetPresenter__fillModel", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent", 
    "_PersonalMissionsWindgetPresenter__goToCampaigns", 
    "_PersonalMissionsWindgetPresenter__goToOperation", 
    "_PersonalMissionsWindgetPresenter__lobbyContext", 
    "_PersonalMissionsWindgetPresenter__onCacheSyncCompleted", 
    "_PersonalMissionsWindgetPresenter__onServerSettingsChanged", 
    "_PersonalMissionsWindgetPresenter__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opsByID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWithoutAwardListBranchActivated, opsByID, unpackedOp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_WeeklyMissions__createWeeklyMissionModel", 
    "_WeeklyMissions__fillWeeklyMissions", 
    "_WeeklyMissions__getCountdown", 
    "_WeeklyMissions__getCountdownF", 
    "_WeeklyMissions__getProgressFromQuest", 
    "_WeeklyMissions__getQuestData", 
    "_WeeklyMissions__getRerollCountdown", 
    "_WeeklyMissions__onReRoll", 
    "_WeeklyMissions__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_firstWeekDay", 
    "_getEvents", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_setRerollInProgress", 
    "_updateCountdownsUntilNextReroll", 
    "_updateModel", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, weeklyQuest, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__fillWeeklyMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, questData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdownF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getProgressFromQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, conditionModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, weeklyQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getRerollCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onReRoll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._firstWeekDay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._markQuestsAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onRerollTimerEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._setRerollInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, questId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateCountdownsUntilNextReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.getSuitableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.isWeeklyQuestsEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateCountdownsUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._setRerollInProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__fillWeeklyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getRerollCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getProgressFromQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getQuestData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._firstWeekDay (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsPMSectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsDailySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsPMSectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsDailySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._updateDailyBlockStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **INHERITS** -> gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange (Runtime class dictionary)