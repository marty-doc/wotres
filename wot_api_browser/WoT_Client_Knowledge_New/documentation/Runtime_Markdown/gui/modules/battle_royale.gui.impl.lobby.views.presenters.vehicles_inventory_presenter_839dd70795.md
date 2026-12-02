# battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter
- **Objects:** 159
- **Updated:** 2026-12-02 10:57:45

## Objects

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/presenters/vehicles_inventory_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleRoyaleVehiclesInventoryPresenter", 
    "CACHE_SYNC_REASON", 
    "CoinType", 
    "IBattleRoyaleController", 
    "ICustomizationService", 
    "IItemsCache", 
    "IRentalsController", 
    "R", 
    "VehicleTooltipView", 
    "VehiclesInventoryModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_prbCtrlEvents", 
    "json", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BattleRoyaleVehiclesInventoryPresenter__brController", 
    "_BattleRoyaleVehiclesInventoryPresenter__customizationService", 
    "_BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus", 
    "_BattleRoyaleVehiclesInventoryPresenter__itemsCache", 
    "_BattleRoyaleVehiclesInventoryPresenter__onCacheResync", 
    "_BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__rentalsCtrl", 
    "_BattleRoyaleVehiclesInventoryPresenter__setItem", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._toModelItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.R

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleTooltipView__brController", 
    "_VehicleTooltipView__fillModel", 
    "_VehicleTooltipView__fillStats", 
    "_VehicleTooltipView__fillStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_VEHICLE_ID", 
    "_initialize", 
    "getCurrentVehicleIntCD", 
    "getCurrentVehicleInventoryId", 
    "getVehicles", 
    "getVehiclesType", 
    "onSelect", 
    "setCurrentVehicleIntCD", 
    "setCurrentVehicleInventoryId", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehiclesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehiclesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._toModelItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)