# comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view
- **Objects:** 192
- **Updated:** 2026-12-02 10:58:40

## Objects

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/comp7_light_battle_results_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsEnv", 
    "Comp7LightBattleResultsSubPresenter", 
    "Comp7LightBattleResultsView", 
    "Comp7LightBattleResultsViewModel", 
    "Comp7LightBattleResultsWindow", 
    "Comp7LightFlagWindow", 
    "DailyTabs", 
    "FairplayViolations", 
    "IBattleResultsService", 
    "IBlurController", 
    "IConnectionManager", 
    "IHangarSpace", 
    "IRoutableView", 
    "ImmediateSceneBlurConfig", 
    "R", 
    "RANDOM_BATTLE_RESULTS_SOUND_SPACE", 
    "SubstateRouter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "checkIfDeserter", 
    "dependency", 
    "getComp7LightProgressionCategoriesPresenters", 
    "getLobbyStateMachine", 
    "partial", 
    "showDailyQuests", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAchievementsSubPresenter__setAchievementsResults", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_Comp7LightBattleResultsView__battleResults", 
    "_Comp7LightBattleResultsView__blurCtrl", 
    "_Comp7LightBattleResultsView__connectionMgr", 
    "_Comp7LightBattleResultsView__createFlagWindow", 
    "_Comp7LightBattleResultsView__hangarSpace", 
    "_Comp7LightBattleResultsView__localStorage", 
    "_POST_BATTLE_BLUR_SETTINGS_KEY", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onOpenMissions", 
    "arenaUniqueID", 
    "blur", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._Comp7LightBattleResultsView__createFlagWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onOpenMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.blur

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.saveLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getRouterType", 
    "getScheduleInfoType", 
    "getTeamStatsType", 
    "getWarningType", 
    "onClose", 
    "onOpenMissions", 
    "router", 
    "scheduleInfo", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "setWarningType", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightFlagWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.DailyTabs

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Vehicle Customization

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Logic, Entities and Components, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.RANDOM_BATTLE_RESULTS_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent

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

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl"
}

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.checkIfDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, fairplayViolation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.getComp7LightProgressionCategoriesPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.SubstateRouter.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightFlagWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getLocalStorage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.saveLocalStorage (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._Comp7LightBattleResultsView__createFlagWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView._onOpenMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsView.blur (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.createBlur (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IBlurController.getSettingsByAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.center (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.area (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.move (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.space (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.destroy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isPremium (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spacePath (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.inited (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.Comp7LightBattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.comp7_light_battle_results_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)