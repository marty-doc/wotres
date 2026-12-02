# gui.impl.lobby.live_ops_web_events.browser_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.live_ops_web_events.browser_view
- **Objects:** 124
- **Updated:** 2026-12-02 11:12:23

## Objects

### gui.impl.lobby.live_ops_web_events.browser_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BrowserView", 
    "CloseWindowWebApi", 
    "IEventsCache", 
    "ILiveOpsWebEventsController", 
    "InjectComponentAdaptor", 
    "LiveOpsWebEventsBrowserView", 
    "LiveOpsWebEventsInjectView", 
    "LiveOpsWebEventsViewMeta", 
    "LiveOpsWebEventsWebApi", 
    "R", 
    "RequestWebApi", 
    "UtilWebApi", 
    "ViewFlags", 
    "createWebHandlers", 
    "dependency", 
    "makeSettings", 
    "webApiCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BrowserView__appLoader", 
    "_BrowserView__closedByUser", 
    "_BrowserView__forceClosed", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__onBrowserObtained", 
    "_BrowserView__onClose", 
    "_BrowserView__savedBackAlpha", 
    "_BrowserView__settings", 
    "_BrowserView__setupBrowser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "onCloseView"
  ], 
  "bases": [
    "gui.impl.common.browser.Browser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__initSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, soundSpaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onBrowserObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__setupBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView.onCloseView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowEventsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getIsFirstEventEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEntryPointSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isHighQualityPreset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventTabVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.postEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.preEventStart

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.previousEventState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_LiveOpsWebEventsBrowserView__liveOpsWebEventsController", 
    "_LiveOpsWebEventsBrowserView__markVisited", 
    "_LiveOpsWebEventsBrowserView__returnCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.common.browser_view.BrowserView"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__returnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView", 
    "markVisited"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.shop.ShopWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.lobby.live_ops_web_events.browser_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi._utilFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.live_ops_web_events.browser_view.createWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.lobby.live_ops_web_events.browser_view.makeSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.live_ops_web_events.browser_view.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView - **INHERITS** -> gui.impl.lobby.common.browser_view.BrowserView (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__markVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__returnCallback (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi - **INHERITS** -> web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi - **INHERITS** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi - **INHERITS** -> web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi._utilFini (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi - **INHERITS** -> web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **INHERITS** -> gui.impl.common.browser.Browser (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onClose (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._finalize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._initialize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onBrowserObtained (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__setupBrowser (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.BrowserView.onCloseView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView - **INHERITS** -> gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView.markVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi - **INHERITS** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_METHOD** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController - **DECLARES_PROPERTY** -> gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)