# comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression
- **Objects:** 144
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/comp7_progression.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattleResultsSubPresenter", 
    "COMP7_TOOLTIPS", 
    "Comp7BattleResultsViewModel", 
    "Comp7ProgressionSubPresenter", 
    "IComp7Controller", 
    "ProgressionItemModel", 
    "SeasonName", 
    "SeasonState", 
    "WarningType", 
    "YearState", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "comp7_model_helpers", 
    "comp7_shared", 
    "dependency", 
    "findFirst", 
    "isDeserter", 
    "meta_view_helper", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.COMP7_TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.bansModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBansModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getCurrentItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPlayerSatisfactionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPreviousScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getProgressionItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getQualificationModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getRatingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getScheduleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getUnRankedBattleTypesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.playerSatisfaction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.qualificationModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.scheduleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setCurrentItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setCurrentScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setPreviousScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setRatingDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setWarningType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter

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

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, prevRating, currentRating, ratingDelta, rank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasRankInactivity", 
    "setHasRankInactivity"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel.getHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel.setHasRankInactivity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LEAVE", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "FINISHED", 
    "NOTSTARTED", 
    "OFFSEASON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.isDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> comp7.gui.impl.lobby.meta_view.meta_view_helper (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.WarningType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonName._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__packProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7ProgressionSubPresenter._Comp7ProgressionSubPresenter__setRankData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.COMP7_TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.YearState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.teamStats (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getRouterType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.bansModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.battleInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getProgressionItemsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getUnRankedBattleTypesType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPreviousScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getAchievements (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getUnRankedBattleTypes (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getRatingDelta (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.additionalBonus (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getBansModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getCurrentItemIndex (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setProgressionItems (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.getWarningType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.router (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.financialReport (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.Comp7BattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel - **INHERITS** -> comp7.gui.impl.gen.view_models.views.lobby.progression_item_base_model.ProgressionItemBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.comp7_progression.ProgressionItemModel.setHasRankInactivity (Runtime class dictionary)