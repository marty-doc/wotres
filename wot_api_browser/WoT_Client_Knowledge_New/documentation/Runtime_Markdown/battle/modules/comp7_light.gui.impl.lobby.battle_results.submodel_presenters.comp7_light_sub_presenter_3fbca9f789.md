# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter
- **Objects:** 78
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/comp7_light_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsSubPresenter", 
    "Comp7LightBattleEfficiencySubPresenter", 
    "Comp7LightBattleInfoSubPresenter", 
    "Comp7LightBattleResultsSubPresenter", 
    "Comp7LightBattleResultsViewModel", 
    "Comp7LightFinancialReportSubPresenter", 
    "Comp7LightTeamStatisticsSubPresenter", 
    "ManageableBonusSubPresenter", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo", 
    "_Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7LightTeamStatisticsSubPresenter__connectionMgr", 
    "_Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ManageableBonusSubPresenter__gameSession", 
    "_ManageableBonusSubPresenter__itemsCache", 
    "_ManageableBonusSubPresenter__lobbyContext", 
    "_ManageableBonusSubPresenter__onLocalStorageUpdated", 
    "_ManageableBonusSubPresenter__onPremiumStatusChanged", 
    "_ManageableBonusSubPresenter__onServerSettingsChanged", 
    "_ManageableBonusSubPresenter__onWotPlusChanged", 
    "_ManageableBonusSubPresenter__onXpBonusApplied", 
    "_ManageableBonusSubPresenter__onXpBonusStatusChanged", 
    "_ManageableBonusSubPresenter__wotPlusController", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_onShowDetails", 
    "arenaUniqueID", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter._Comp7LightTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.Comp7LightBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.comp7_light_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)