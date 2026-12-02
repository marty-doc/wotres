# battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view
- **Objects:** 98
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/vehicle_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CoinType", 
    "IBattleRoyaleController", 
    "InventoryContext", 
    "R", 
    "StatusBlockConstructor", 
    "VehicleTooltipView", 
    "VehicleTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "br_helpers", 
    "dependency", 
    "getVehicleProperties", 
    "setEventInfo", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType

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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getParamsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getStatsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.R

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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StatusBlockConstructor__getTechTreeVehicleStatus", 
    "_StatusBlockConstructor__getVehicleStatus", 
    "_StatusBlockConstructor__lobbyContext", 
    "_getHeaderFormatter", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showCustomStates, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._getHeaderFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statusLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView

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

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "dailyBonus", 
    "eventInfo", 
    "getDailyBonusType", 
    "getEventInfoType", 
    "getStatusLevel", 
    "getStatusText", 
    "getTechType", 
    "getVehicleName", 
    "getVehicleNation", 
    "getVehicleType", 
    "setStatusLevel", 
    "setStatusText", 
    "setVehicleName", 
    "setVehicleNation", 
    "setVehicleType", 
    "tech"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.dailyBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getDailyBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getTechType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.tech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.getVehicleProperties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Vehicles

## Relationships

- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipView._VehicleTooltipView__fillStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext - **INHERITS** -> gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getStatsConfiguration (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.buildItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.InventoryContext.getParamsConfiguration (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view - **IMPORTS** -> gui.Scaleform.daapi.view.common.battle_royale.br_helpers (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.CoinType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor.construct (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleNation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getTechType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleNation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setStatusText (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getStatusText (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.dailyBonus (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.tech (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getVehicleType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.setVehicleName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.vehicle_tooltip_view.VehicleTooltipViewModel.getDailyBonusType (Runtime class dictionary)