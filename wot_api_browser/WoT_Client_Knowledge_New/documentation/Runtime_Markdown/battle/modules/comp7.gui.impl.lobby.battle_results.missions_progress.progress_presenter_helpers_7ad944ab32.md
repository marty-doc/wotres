# comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers
- **Objects:** 124
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/missions_progress/progress_presenter_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CommonBattleQuestsProgressPresenter", 
    "Comp7CustomizationProgressPresenter", 
    "Comp7WeeklyMissionsProgressPresenter", 
    "IEventsCache", 
    "NewModuleVehicleProgressPresenter", 
    "absolute_import", 
    "collectProgressionPresenters", 
    "comp7CommonBattleQuestsProgressFilter", 
    "comp7CustomizationQuestsProgressFilter", 
    "comp7VehicleProgressFilter", 
    "comp7WeeklyQuestsProgressFilter", 
    "dependency", 
    "getComp7ProgressionCategoriesPresenters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, questModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, File System and Packages, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_Comp7CustomizationProgressPresenter__createModel", 
    "_Comp7CustomizationProgressPresenter__eventsCache", 
    "_Comp7CustomizationProgressPresenter__getCustomizationData", 
    "_Comp7CustomizationProgressPresenter__getEarnedPoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_updateModel", 
    "createToolTip", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, pCur, pPrev, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pCur, pPrev, isCompleted, totalProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_Comp7WeeklyMissionsProgressPresenter__comp7WeeklyQuestsCtrl", 
    "_Comp7WeeklyMissionsProgressPresenter__getEarnedPoints", 
    "_Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount", 
    "_Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest", 
    "_Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress", 
    "_Comp7WeeklyMissionsProgressPresenter__packBonuses", 
    "_Comp7WeeklyMissionsProgressPresenter__packQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateModel", 
    "_Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pCur, pPrev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, pCur, pPrev, reset, complete, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID, packedBonuses, packedTooltips)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter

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

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, unlockProps, avgBattlesTillUnlock)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.collectProgressionPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7CommonBattleQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7CustomizationQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Vehicle Customization, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7VehicleProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.comp7WeeklyQuestsProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.getComp7ProgressionCategoriesPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getCustomizationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7CustomizationProgressPresenter._Comp7CustomizationProgressPresenter__createModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNextTokenQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getEarnedPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getTokenQuestProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__getNeededTokensCount (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packUncompletedTokenQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__packQuestModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateRewardsInTooltips (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.Comp7WeeklyMissionsProgressPresenter._Comp7WeeklyMissionsProgressPresenter__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onNavigate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__onPremiumXpBonusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockModule (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._NewModuleVehicleProgressPresenter__createUnlockVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.NewModuleVehicleProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getGroups (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isStarted (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.start (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.stop (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getActions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.update (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getViewAlias (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onNavigate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateProgress (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__setQuestNavigationStatus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.getPathToResource (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__onEventsUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.missions_progress.progress_presenter_helpers.CommonBattleQuestsProgressPresenter._CommonBattleQuestsProgressPresenter__createModel (Runtime class dictionary)