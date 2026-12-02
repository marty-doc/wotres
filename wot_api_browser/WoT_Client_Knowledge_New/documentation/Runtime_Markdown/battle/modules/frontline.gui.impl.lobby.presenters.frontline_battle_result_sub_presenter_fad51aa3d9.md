# frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter
- **Objects:** 56
- **Updated:** 2026-12-02 10:59:13

## Objects

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/frontline_battle_result_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleResultsSubPresenter", 
    "FrontlineBattleAchievementsSubPresenter", 
    "FrontlineBattleEfficiencySubPresenter", 
    "FrontlineBattleInfoSubPresenter", 
    "FrontlineBattleResultsSubPresenter", 
    "FrontlineFinancialReportSubPresenter", 
    "FrontlineTeamStatisticsSubPresenter", 
    "PostBattleResultsViewModel", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter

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
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter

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

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getVehBattleResultsModel", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, battleResults, vehIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontlineTeamStatisticsSubPresenter__connectionMgr", 
    "_FrontlineTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineFinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter._FrontlineBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.teamStats (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.battleInfo (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.setAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.getRouterType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.router (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.frontline_battle_result_sub_presenter.PostBattleResultsViewModel.financialReport (Runtime property descriptor)