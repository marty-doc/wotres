# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency
- **Objects:** 72
- **Updated:** 2026-12-02 10:58:41

## Objects

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/battle_efficiency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleResultsCriticalDamageTooltipView", 
    "BattleResultsStatsTooltipView", 
    "BattleResultsSubPresenter", 
    "Comp7LightBattleEfficiencySubPresenter", 
    "Comp7LightBattleResultsViewModel", 
    "DetailedPersonalEfficiencyItemModel", 
    "DetailedPersonalEfficiencyModel", 
    "R", 
    "absolute_import", 
    "getEfficiencyParametersToPropertiesMap", 
    "getEnemies", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleResultsCriticalDamageTooltipView__packContent", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Damage and Destruction, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Damage and Destruction, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Damage and Destruction, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView"
}

**Additional Topics:** Damage and Destruction, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleResultsStatsTooltipView__packContent", 
    "_TOOLTIPS_PACKER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "arenaUniqueID"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._TOOLTIPS_PACKER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CRITICAL_DAMAGE", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "KILLED", 
    "NO_DAMAGE_DIRECT_HITS_RECIEVEVD", 
    "PIERCINGS", 
    "RICKOCHETS_RECEIVED", 
    "SPOTTED", 
    "STUN", 
    "STUN_COUNT", 
    "_initialize", 
    "getParamType", 
    "getValue", 
    "setParamType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getDatabaseID", 
    "getPersonalEfficiencyItems", 
    "getPersonalEfficiencyItemsType", 
    "getUserName", 
    "setDatabaseID", 
    "setPersonalEfficiencyItems", 
    "setUserName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEfficiencyParametersToPropertiesMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.getEnemies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsCriticalDamageTooltipView._BattleResultsCriticalDamageTooltipView__packContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._TOOLTIPS_PACKER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView.arenaUniqueID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.BattleResultsStatsTooltipView._BattleResultsStatsTooltipView__packContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItemsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setDatabaseID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getPersonalEfficiencyItems (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getDatabaseID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.setPersonalEfficiencyItems (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyModel.getUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.getParamType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel.setParamType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.DetailedPersonalEfficiencyItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.router (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter._Comp7LightBattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.battle_results.submodel_presenters.battle_efficiency.Comp7LightBattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)