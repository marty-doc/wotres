# gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget
- **Objects:** 202
- **Updated:** 2026-12-02 11:13:55

## Objects

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/personal_missions_widget.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "ILobbyContext", 
    "ISettingsCore", 
    "MIN_PM_POINTS", 
    "OperationStatus", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMission3", 
    "PersonalMissionsModel", 
    "PersonalMissionsWindgetPresenter", 
    "R", 
    "State", 
    "ViewComponent", 
    "_NEXT_OP_AVAILABLE", 
    "_OP_NOT_COMPLETE", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getBranchesSortedPmOperations", 
    "getCheckedPMPointsKey", 
    "getCurrentOperationLastInstalledDetail", 
    "getDetailNameByToken", 
    "getDetailedOperationStatus", 
    "getPersonalMissionData", 
    "getVehicleDetails", 
    "setPersonalMissionData", 
    "showPersonalMissionCampaignSelectorWindow", 
    "showPersonalMissionMainWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.MIN_PM_POINTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "AVAILABLE", 
    "CAMPAIGN_FINISHED", 
    "COMPLETED", 
    "NEXT_OPERATION_AVAILABLE", 
    "NOT_ALL_COMPLETED", 
    "NOT_ALL_COMPLETED_WITH_HONOR", 
    "PAUSED", 
    "PRECEDING_OPERATION_NOT_COMPLETED", 
    "REQUIRES_VEHICLE", 
    "VEHICLE_IS_IN_BATTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_BRANCH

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_SWITCHES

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMission3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getAllOperationsCompleted", 
    "getCampaignName", 
    "getCurrentOperationId", 
    "getCurrentOperationName", 
    "getCurrentProgress", 
    "getDetailId", 
    "getNextOperationId", 
    "getNextOperationName", 
    "getPreviousProgress", 
    "getStageNumber", 
    "getState", 
    "getTotalProgress", 
    "getVehicleName", 
    "goToCampaigns", 
    "goToOperation", 
    "setAllOperationsCompleted", 
    "setCampaignName", 
    "setCurrentOperationId", 
    "setCurrentOperationName", 
    "setCurrentProgress", 
    "setDetailId", 
    "setNextOperationId", 
    "setNextOperationName", 
    "setPreviousProgress", 
    "setStageNumber", 
    "setState", 
    "setTotalProgress", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getAllOperationsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getDetailId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getPreviousProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getStageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setAllOperationsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setDetailId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setPreviousProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setStageNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, operation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opsByID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isWithoutAwardListBranchActivated, opsByID, unpackedOp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.R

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CAMPAIGN_NOT_ACTIVATED", 
    "COMPLETED", 
    "COMPLETED_WITH_HONORS", 
    "IN_PROGRESS", 
    "IN_PROGRESS_FOR_HONORS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget._NEXT_OP_AVAILABLE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.impl.gen.view_models.views.lobby.personal_missions_30.operation_status_model.OperationStatus"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getBranchesSortedPmOperations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getCheckedPMPointsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (branchID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getCurrentOperationLastInstalledDetail

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getDetailNameByToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getDetailedOperationStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getPersonalMissionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.getVehicleDetails

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.setPersonalMissionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.showPersonalMissionCampaignSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.showPersonalMissionMainWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCampaignName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setPreviousProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getNextOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCampaignName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setDetailId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getTotalProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setTotalProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setNextOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getPreviousProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getAllOperationsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setCurrentOperationName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getStageNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setStageNumber (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getCurrentOperationId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setAllOperationsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.getDetailId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsModel.setState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.OperationStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.State._member_type_ (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget - **EXPOSES_RUNTIME_INSTANCE** -> gui.impl.gen.view_models.views.lobby.personal_missions_30.operation_status_model.OperationStatus (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PersonalMission3 - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.personal_missions_widget - **IMPORTS** -> typing (Runtime module namespace reference)