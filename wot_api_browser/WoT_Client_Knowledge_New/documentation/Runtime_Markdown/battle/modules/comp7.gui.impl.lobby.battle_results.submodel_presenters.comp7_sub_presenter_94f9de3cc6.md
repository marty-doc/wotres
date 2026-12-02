# comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter
- **Objects:** 111
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsSubPresenter", 
    "Comp7BattleEfficiencySubPresenter", 
    "Comp7BattleInfoSubPresenter", 
    "Comp7BattleResultsSubPresenter", 
    "Comp7BattleResultsViewModel", 
    "Comp7FinancialReportSubPresenter", 
    "Comp7ProgressionSubPresenter", 
    "Comp7TeamStatisticsSubPresenter", 
    "Comp7VehicleBanSubPresenter", 
    "ManageableBonusSubPresenter", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7BattleEfficiencySubPresenter__comp7Controller", 
    "_Comp7BattleEfficiencySubPresenter__itemsCache", 
    "_Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "_Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "bansModel", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBansModelType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getCurrentItemIndex", 
    "getCurrentScore", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getPreviousScore", 
    "getProgressionItems", 
    "getProgressionItemsType", 
    "getQualificationModelType", 
    "getRatingDelta", 
    "getRouterType", 
    "getScheduleInfoType", 
    "getTeamStatsType", 
    "getTopPercentage", 
    "getUnRankedBattleTypes", 
    "getUnRankedBattleTypesType", 
    "getWarningType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "qualificationModel", 
    "router", 
    "scheduleInfo", 
    "setAchievements", 
    "setCurrentItemIndex", 
    "setCurrentScore", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "setPreviousScore", 
    "setProgressionItems", 
    "setRatingDelta", 
    "setTopPercentage", 
    "setUnRankedBattleTypes", 
    "setWarningType", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.bansModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBansModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPlayerSatisfactionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPreviousScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getQualificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRatingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.playerSatisfaction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.qualificationModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPreviousScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setRatingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7ProgressionSubPresenter__comp7Controller", 
    "_Comp7ProgressionSubPresenter__packProgressionData", 
    "_Comp7ProgressionSubPresenter__setProgressionItems", 
    "_Comp7ProgressionSubPresenter__setQualificationData", 
    "_Comp7ProgressionSubPresenter__setRankData", 
    "_Comp7ProgressionSubPresenter__setUnRankedBattleTypes", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, prevRating, currentRating, ratingDelta, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7TeamStatisticsSubPresenter__connectionMgr", 
    "_Comp7TeamStatisticsSubPresenter__getContextMenuArgs", 
    "_Comp7TeamStatisticsSubPresenter__onTeamStatsSorted", 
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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Comp7VehicleBanSubPresenter__itemsCache", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter._Comp7BattleEfficiencySubPresenter__packVehicleSummarizeEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.battle_info.BattleInfoSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7VehicleBanSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.bansModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getBansModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.router (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7BattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter._Comp7TeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.Comp7TeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)