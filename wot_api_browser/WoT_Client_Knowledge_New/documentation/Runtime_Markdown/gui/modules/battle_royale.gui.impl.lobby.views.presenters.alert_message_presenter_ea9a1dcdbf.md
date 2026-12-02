# battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter
- **Objects:** 120
- **Updated:** 2026-12-02 10:57:44

## Objects

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/alert_message_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AlertMessageModel", 
    "AlertMessagePresenter", 
    "AlertType", 
    "BattleRoyaleModeState", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "ViewComponent", 
    "_BATTLE_ROYALE_MODE_STATE_TO_ALERT_TYPE", 
    "absolute_import", 
    "dependency", 
    "json", 
    "showBattleRoyalePrimeTime", 
    "time_utils"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getAlertType", 
    "getBattleSchedule", 
    "getBattleScheduleType", 
    "onChangeServer", 
    "setAlertType", 
    "setBattleSchedule"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getAlertType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleScheduleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setAlertType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setBattleSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_AlertMessagePresenter__battleRoyaleController", 
    "_AlertMessagePresenter__lobbyContext", 
    "_AlertMessagePresenter__onChangeServer", 
    "_AlertMessagePresenter__update", 
    "_AlertMessagePresenter__updateBattleSchedule", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onChangeServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CEASEFIREALLSERVERS", 
    "CEASEFIRECURRENTSERVER", 
    "MODEISFINISHED", 
    "MODEISUNAVAILABLE", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.showBattleRoyalePrimeTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.setAlertType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getBattleScheduleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessageModel.getAlertType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__updateBattleSchedule (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.AlertMessagePresenter._AlertMessagePresenter__onChangeServer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.alert_message_presenter.BattleRoyaleModeState._member_type_ (Runtime class dictionary)