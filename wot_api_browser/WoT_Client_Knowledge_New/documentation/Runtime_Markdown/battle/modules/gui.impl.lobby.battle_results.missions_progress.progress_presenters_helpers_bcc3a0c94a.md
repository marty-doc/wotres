# gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers
- **Objects:** 214
- **Updated:** 2026-12-02 11:10:52

## Objects

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/progress_presenters_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "BattleMattersProgressPresenter", 
    "BattlePassProgressPresenter", 
    "ChallengesMissionsProgressPresenter", 
    "CommonBattleQuestsProgressPresenter", 
    "DailyMissionsProgressPresenter", 
    "IEventsCache", 
    "NewModuleVehicleProgressPresenter", 
    "PersonalMissionsProgressPresenter", 
    "PrestigeProgressPresenter", 
    "ProgressPresenterEntry", 
    "WeeklyMissionsProgressPresenter", 
    "battleMattersProgressFilter", 
    "battlePassProgressFilter", 
    "challengesMissionsProgressFilter", 
    "collectProgressionPresenters", 
    "commonBattleQuestsProgressFilter", 
    "dailyQuestsProgressFilter", 
    "dependency", 
    "getProgressionCategoriesPresenters", 
    "namedtuple", 
    "personalMissionProgressFilter", 
    "prestigeProgressFilter", 
    "registerProgressionPresenter", 
    "vehicleProgressFilter", 
    "weeklyQuestsProgressFilter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_MATTERS", 
    "BATTLE_PASS", 
    "CHALLENGES_MISSIONS", 
    "COMMON_QUESTS", 
    "COMP7_CUSTOMISATION_QUESTS", 
    "COMP7_WEEKLY_QUESTS", 
    "DAILY_QUESTS", 
    "HO_CHALLENGE", 
    "PERSONAL_MISSONS_3", 
    "PRESTIGE", 
    "RESEARCH_NEW_MODULES_AND_VEHICLES", 
    "WEEKLY_QUESTS", 
    "WR_RANDOM_QUESTS"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_BattleMattersProgressPresenter__battleMattersController", 
    "_BattleMattersProgressPresenter__createQuestModel", 
    "_BattleMattersProgressPresenter__eventsCache", 
    "_BattleMattersProgressPresenter__onNavigate", 
    "_BattleMattersProgressPresenter__settingsCore", 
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
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._BattleMattersProgressPresenter__createQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, pCur, pPrev, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._BattleMattersProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_BattlePassProgressPresenter__battlePassController", 
    "_BattlePassProgressPresenter__onNavigate", 
    "_BattlePassProgressPresenter__onSeasonStateChanged", 
    "_BattlePassProgressPresenter__onSettingsChange", 
    "_BattlePassProgressPresenter__packAwards", 
    "_BattlePassProgressPresenter__packBattlePassProgress", 
    "_BattlePassProgressPresenter__packExternalPoints", 
    "_BattlePassProgressPresenter__wotPlusController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onSeasonStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, currentChapter, level, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packBattlePassProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packExternalPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ChallengesMissionsProgressPresenter__challenges", 
    "_ChallengesMissionsProgressPresenter__createModel", 
    "_ChallengesMissionsProgressPresenter__eventsCache", 
    "_ChallengesMissionsProgressPresenter__onNavigate", 
    "_ChallengesMissionsProgressPresenter__setNavigationStatus", 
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
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeQuestModel, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__setNavigationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CommonBattleQuestsProgressPresenter__createModel", 
    "_CommonBattleQuestsProgressPresenter__eventsCache", 
    "_CommonBattleQuestsProgressPresenter__getTooltipData", 
    "_CommonBattleQuestsProgressPresenter__onEventsUpdate", 
    "_CommonBattleQuestsProgressPresenter__onNavigate", 
    "_CommonBattleQuestsProgressPresenter__setQuestNavigationStatus", 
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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DailyMissionsProgressPresenter__createModel", 
    "_DailyMissionsProgressPresenter__eventsCache", 
    "_DailyMissionsProgressPresenter__getTooltipData", 
    "_DailyMissionsProgressPresenter__onNavigate", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, reset, complete, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache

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

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_NewModuleVehicleProgressPresenter__createUnlockModule", 
    "_NewModuleVehicleProgressPresenter__createUnlockVehicle", 
    "_NewModuleVehicleProgressPresenter__onNavigate", 
    "_NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "finalize", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps, avgBattlesTillUnlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_PersonalMissionsProgressPresenter__eventsCache", 
    "_PersonalMissionsProgressPresenter__fillRewards", 
    "_PersonalMissionsProgressPresenter__getCampaignStatus", 
    "_PersonalMissionsProgressPresenter__getTooltipData", 
    "_PersonalMissionsProgressPresenter__lobbyContext", 
    "_PersonalMissionsProgressPresenter__onNavigate", 
    "_PersonalMissionsProgressPresenter__onServerSettingsChanged", 
    "_PersonalMissionsProgressPresenter__onSwitcherUpdated", 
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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId, rewardsModel, bonuses, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getCampaignStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isQuestFullyCompleted, pmOperations, operationFromPBS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onSwitcherUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PrestigeProgressPresenter__lobbyContext", 
    "_PrestigeProgressPresenter__onNavigate", 
    "_PrestigeProgressPresenter__onServerSettingChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ProgressPresenterEntry(progressFilter, presenter)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter", 
    "progressFilter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ProgressPresenterEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ProgressPresenterEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry.presenter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry.progressFilter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyMissionsProgressPresenter__eventsCache", 
    "_WeeklyMissionsProgressPresenter__getTooltipData", 
    "_WeeklyMissionsProgressPresenter__onNavigate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_onLoading", 
    "_packBonuses", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pCur, pPrev, reset, complete, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pCur, model, data, questTokensConvertion, questTokensCount, complete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.battleMattersProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.battlePassProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.challengesMissionsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.collectProgressionPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.commonBattleQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.dailyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.getProgressionCategoriesPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.personalMissionProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.prestigeProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.registerProgressionPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questCategory, itemClsTuplesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.vehicleProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.weeklyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._getModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._PrestigeProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PrestigeProgressPresenter._PrestigeProgressPresenter__onServerSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._BattleMattersProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._BattleMattersProgressPresenter__createQuestModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattleMattersProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onSwitcherUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getCampaignStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__fillRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.NewModuleVehicleProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._ChallengesMissionsProgressPresenter__setNavigationStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ChallengesMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry.progressFilter (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry.presenter (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.ProgressPresenterEntry._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onSeasonStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packBattlePassProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.BattlePassProgressPresenter._BattlePassProgressPresenter__packExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.progress_presenters_helpers.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__onNavigate (Runtime class dictionary)