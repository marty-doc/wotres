# battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter
- **Objects:** 87
- **Updated:** 2026-12-02 10:57:44

## Objects

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_type_selector_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleRoyaleSubMode", 
    "BattleType", 
    "BattleTypeSelectorPresenter", 
    "BattleTypeSelectorViewModel", 
    "BattleTypeToSubMode", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "SubModeIdToBattleType", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleRoyaleSubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_RANGE", 
    "SOLO_DYNAMIC_MODE_ID", 
    "SOLO_MODE_ID", 
    "SQUAD_MODE_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PLATOON", 
    "SOLO", 
    "TEAM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleTypeSelectorPresenter__addListeners", 
    "_BattleTypeSelectorPresenter__battleRoyaleController", 
    "_BattleTypeSelectorPresenter__onSelectTab", 
    "_BattleTypeSelectorPresenter__onSubModeUpdated", 
    "_BattleTypeSelectorPresenter__removeListeners", 
    "_BattleTypeSelectorPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getAnimationState", 
    "getIsHintShown", 
    "getSelectedTab", 
    "onSelectTab", 
    "setAnimationState", 
    "setIsHintShown", 
    "setSelectedTab"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getIsHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setIsHintShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSelectTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__addListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__removeListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter._BattleTypeSelectorPresenter__onSubModeUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getIsHintShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setIsHintShown (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setSelectedTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.setAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleTypeSelectorViewModel.getSelectedTab (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_type_selector_presenter.BattleRoyaleSubMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)