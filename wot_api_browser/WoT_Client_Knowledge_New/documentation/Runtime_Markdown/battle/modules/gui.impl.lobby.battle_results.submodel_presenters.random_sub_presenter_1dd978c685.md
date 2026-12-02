# gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter
- **Objects:** 87
- **Updated:** 2026-12-02 11:10:57

## Objects

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/submodel_presenters/random_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleEfficiencySubPresenter", 
    "BattleInfoSubPresenter", 
    "BattleResultsSubPresenter", 
    "FinancialReportSubPresenter", 
    "ManageableBonusSubPresenter", 
    "PlayerSatisfactionSubPresenter", 
    "RandomBattleResultsSubPresenter", 
    "RandomBattleResultsViewModel", 
    "TeamStatisticsSubPresenter", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattleEfficiencySubPresenter__packBaseCaptureInfo", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalEfficiency", 
    "_BattleEfficiencySubPresenter__packDetailedPersonalInfo", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._onShowDetails

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_PlayerSatisfactionSubPresenter__battleResults", 
    "_getEvents", 
    "arenaUniqueId", 
    "getViewModelType", 
    "packBattleResults", 
    "selectedChoice", 
    "viewModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.arenaUniqueId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.selectedChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter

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

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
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
    "getPlayerSatisfactionType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPlayerSatisfactionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.playerSatisfaction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TeamStatisticsSubPresenter__connectionMgr", 
    "_TeamStatisticsSubPresenter__getContextMenuArgs", 
    "_TeamStatisticsSubPresenter__onTeamStatsSorted", 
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

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__getContextMenuArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__onTeamStatsSorted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleInfoSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packBaseCaptureInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter._BattleEfficiencySubPresenter__packDetailedPersonalInfo (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleEfficiencySubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._TeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.TeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.arenaUniqueId (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.selectedChoice (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.PlayerSatisfactionSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.teamStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.battleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.financialReport (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.RandomBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onLocalStorageUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onWotPlusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._onShowDetails (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter._ManageableBonusSubPresenter__onPremiumStatusChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.submodel_presenters.random_sub_presenter.ManageableBonusSubPresenter.getViewModelType (Runtime class dictionary)