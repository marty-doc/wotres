# gui.impl.lobby.mapbox.mapbox_progression_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.mapbox.mapbox_progression_view
- **Objects:** 252
- **Updated:** 2026-12-02 11:12:31

## Objects

### gui.impl.lobby.mapbox.mapbox_progression_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mapbox/mapbox_progression_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "IEventsCache", 
    "IGuiLoader", 
    "IMapboxController", 
    "InjectComponentAdaptor", 
    "MapModel", 
    "MapboxProgressionModel", 
    "MapboxProgressionView", 
    "MapboxProgressionsComponent", 
    "MissionsMapboxViewMeta", 
    "PeriodicNotifier", 
    "ProgressionRewardModel", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "SPECIAL_CARDS", 
    "SelectorBattleTypesUtils", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "Waiting", 
    "WindowLayer", 
    "WindowStatus", 
    "_logger", 
    "dependency", 
    "g_prbCtrlEvents", 
    "getMapboxBonusPacker", 
    "getMapboxRewardTooltip", 
    "getTillTimeByResource", 
    "logging", 
    "packMapboxRewardModelAndTooltip", 
    "prepareProgressionData", 
    "showBrowserOverlayView", 
    "showHangar", 
    "showMapboxIntro", 
    "time_utils", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor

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

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._addInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._createInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._destroyInjected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._injectView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._onPopulate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._removeInjectContentListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.getInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.isFlashComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.registerFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.unregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIsBubble", 
    "getIsSpecial", 
    "getMapBattles", 
    "getMapBattlesPlayed", 
    "getMapName", 
    "getMapSurveyPassed", 
    "getRating", 
    "setIsBubble", 
    "setIsSpecial", 
    "setMapBattles", 
    "setMapBattlesPlayed", 
    "setMapName", 
    "setMapSurveyPassed", 
    "setRating"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapSurveyPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapSurveyPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_initialize", 
    "getEndEvent", 
    "getHasInfoPage", 
    "getIsDataSynced", 
    "getIsError", 
    "getIsMapboxModeSelected", 
    "getIsOverlapped", 
    "getMaps", 
    "getPrevTotalBattlesPlayed", 
    "getProgressionRewards", 
    "getRating", 
    "getStartEvent", 
    "getTimeTillProgressionRestart", 
    "getTotalBattles", 
    "getTotalBattlesPlayed", 
    "onAnimationEnded", 
    "onClose", 
    "onRemoveBubble", 
    "onSelectMapboxBattle", 
    "onShowInfo", 
    "onShowSurvey", 
    "setEndEvent", 
    "setHasInfoPage", 
    "setIsDataSynced", 
    "setIsError", 
    "setIsMapboxModeSelected", 
    "setIsOverlapped", 
    "setMaps", 
    "setPrevTotalBattlesPlayed", 
    "setProgressionRewards", 
    "setRating", 
    "setStartEvent", 
    "setTimeTillProgressionRestart", 
    "setTotalBattles", 
    "setTotalBattlesPlayed"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getEndEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getHasInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsDataSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsMapboxModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsOverlapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getMaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getPrevTotalBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getProgressionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getStartEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTimeTillProgressionRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setEndEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setHasInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsDataSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsMapboxModeSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsOverlapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setMaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setPrevTotalBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setProgressionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setStartEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTimeTillProgressionRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_MapboxProgressionView__addListeners", 
    "_MapboxProgressionView__doRemoveBubble", 
    "_MapboxProgressionView__eventsCache", 
    "_MapboxProgressionView__fillMaps", 
    "_MapboxProgressionView__getDeltaTime", 
    "_MapboxProgressionView__getInfoPageUrl", 
    "_MapboxProgressionView__gui", 
    "_MapboxProgressionView__mapboxController", 
    "_MapboxProgressionView__notifier", 
    "_MapboxProgressionView__onAnimationEnded", 
    "_MapboxProgressionView__onClose", 
    "_MapboxProgressionView__onPreQueueJoined", 
    "_MapboxProgressionView__onProgressionDataUpdated", 
    "_MapboxProgressionView__onRemoveBubble", 
    "_MapboxProgressionView__onSelectMapboxBattle", 
    "_MapboxProgressionView__onSettingsUpdated", 
    "_MapboxProgressionView__onShowInfo", 
    "_MapboxProgressionView__onShowSurvey", 
    "_MapboxProgressionView__onSurveyCompleted", 
    "_MapboxProgressionView__onWindowStatusChanged", 
    "_MapboxProgressionView__packRewards", 
    "_MapboxProgressionView__removeListeners", 
    "_MapboxProgressionView__setErrorStatus", 
    "_MapboxProgressionView__showViewCallback", 
    "_MapboxProgressionView__tooltips", 
    "_MapboxProgressionView__updateProgressionAlert", 
    "_MapboxProgressionView__updateProgressionData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__doRemoveBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__fillMaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, progressionData, actualSeason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getInfoPageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onAnimationEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onPreQueueJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onProgressionDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onRemoveBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSelectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__packRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__setErrorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionAlert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeInjectView", 
    "markVisited"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent._makeInjectView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta.as_showViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Timers and Scheduling

### gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication, Timers and Scheduling

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getNumBattles", 
    "getRewards", 
    "getRewardsType", 
    "setNumBattles", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getNumBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setNumBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "HISTORICAL", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANKED", 
    "SORTIE", 
    "STORY_MODE", 
    "UNIT", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mapbox.mapbox_progression_view.Waiting"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.mapbox.mapbox_progression_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.getMapboxBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.getMapboxRewardTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, tooltipData, parentWindow)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.getTillTimeByResource

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.mapbox.mapbox_progression_view.packMapboxRewardModelAndTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mapbox.mapbox_progression_view.prepareProgressionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mapsData, validMaps)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.showMapboxIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mapbox.mapbox_progression_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onRemoveBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSelectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getDeltaTime (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__doRemoveBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowInfo (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onShowSurvey (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__updateProgressionAlert (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onProgressionDataUpdated (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__getInfoPageUrl (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onClose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__addListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onAnimationEnded (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onPreQueueJoined (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__packRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__fillMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__setErrorStatus (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionView._MapboxProgressionView__onSettingsUpdated (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.isActive (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.showSurvey (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IMapboxController.surveyManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getNumBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.setNumBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ProgressionRewardModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **INHERITS** -> gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsMapboxModeSelected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsOverlapped (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getEndEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setStartEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setHasInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setEndEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsOverlapped (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getProgressionRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsError (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsDataSynced (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getMaps (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsMapboxModeSelected (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getStartEvent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getIsDataSynced (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getHasInfoPage (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTimeTillProgressionRestart (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getPrevTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.getTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setPrevTotalBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setProgressionRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setIsError (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionModel.setTimeTillProgressionRestart (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent - **INHERITS** -> gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent.markVisited (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapboxProgressionsComponent._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapName (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapSurveyPassed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapName (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setMapBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapBattles (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsBubble (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getRating (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MapModel - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MapModel.getMapSurveyPassed (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.MissionsMapboxViewMeta.as_showViewS (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mapbox.mapbox_progression_view.IGuiLoader.tutorial (Runtime property descriptor)