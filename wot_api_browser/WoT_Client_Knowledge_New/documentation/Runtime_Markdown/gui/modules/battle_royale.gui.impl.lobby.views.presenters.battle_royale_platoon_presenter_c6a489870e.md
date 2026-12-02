# battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter
- **Objects:** 63
- **Updated:** 2026-12-02 10:57:44

## Objects

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/battle_royale_platoon_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleRoyalePlatoonPresenter", 
    "IBattleRoyaleController", 
    "PlatoonPresenter", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyalePlatoonPresenter__battleRoyaleController", 
    "_BattleRoyalePlatoonPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.lobby.page.platoon_presenter.PlatoonPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._BattleRoyalePlatoonPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_PlatoonPresenter__appLoader", 
    "_PlatoonPresenter__getPlayerIndex", 
    "_PlatoonPresenter__getTooltip", 
    "_PlatoonPresenter__hangarGuiCtrl", 
    "_PlatoonPresenter__isNotAllowedQueueType", 
    "_PlatoonPresenter__onUpdatePrbControls", 
    "_PlatoonPresenter__platoonCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onInPlatoonAction", 
    "_onLoading", 
    "_onUpdatePlatoon", 
    "createPopOver", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPrbEntitySwitched", 
    "onUnitSizeChanged", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extendedSquadInfoVo, isInSquad)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onInPlatoonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onUpdatePlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter - **INHERITS** -> gui.impl.lobby.page.platoon_presenter.PlatoonPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._BattleRoyalePlatoonPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.BattleRoyalePlatoonPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getListeners (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__onUpdatePrbControls (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onUnitSizeChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onInPlatoonAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__isNotAllowedQueueType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getPlayerIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onUpdatePlatoon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onEnqueued (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter._PlatoonPresenter__getTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.PlatoonPresenter.onDequeued (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.battle_royale_platoon_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)