# battle_royale.gui.impl.lobby.br_helpers.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.br_helpers.utils
- **Objects:** 53
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.br_helpers.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleRoyaleBattleResultsState", 
    "CoinType", 
    "IBattleRoyaleController", 
    "SubMode", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine", 
    "isBattleResultsStateEntered", 
    "setEventInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getViewKey", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.CoinType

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

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.CoinType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.CoinType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.br_helpers.utils.SubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "STPATRICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.SubMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.br_helpers.utils.SubMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.isBattleResultsStateEntered

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.impl.lobby.br_helpers.utils.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- battle_royale.gui.impl.lobby.br_helpers.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.br_helpers.utils.SubMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.SubMode - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.SubMode._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.serializeParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState.getViewKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onExited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.BattleRoyaleBattleResultsState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.CoinType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.CoinType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.CoinType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.br_helpers.utils.IBattleRoyaleController.getStats (Runtime class dictionary)