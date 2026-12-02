# comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers
- **Objects:** 75
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/progress_presenter_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Comp7LightProgressionQuestsPresenter", 
    "IEventsCache", 
    "absolute_import", 
    "collectProgressionPresenters", 
    "comp7LightProgressionQuestsOnlyFilter", 
    "dependency", 
    "getComp7LightProgressionCategoriesPresenters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_Comp7LightProgressionQuestsPresenter__createModel", 
    "_Comp7LightProgressionQuestsPresenter__getTooltipData", 
    "_Comp7LightProgressionQuestsPresenter__onNavigate", 
    "_PLUGIN_PATH", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.collectProgressionPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7LightProgressionQuestsOnlyFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.getComp7LightProgressionCategoriesPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateProgress (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData (Runtime class dictionary)