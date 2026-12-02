# battle_royale.gui.impl.lobby.views.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.states
- **Objects:** 128
- **Updated:** 2026-12-02 10:57:45

## Objects

### battle_royale.gui.impl.lobby.views.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BATTLEROYALE_ALIASES", 
    "BattleRoyaleBattleResultsState", 
    "BattleRoyaleHangarState", 
    "BattleRoyaleModeState", 
    "BattleRoyalePrimeTimeState", 
    "BattleRoyaleProgressionState", 
    "BattleRoyaleTournamentQueueState", 
    "BattleRoyaleVehicleInfoState", 
    "HijackTransition", 
    "IBRProgressionOnTokensController", 
    "IBattleRoyaleController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "PostBattleResultsStateMixin", 
    "R", 
    "SFViewLobbyState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TransitionType", 
    "ViewKey", 
    "ViewLobbyState", 
    "WeakMethodProxy", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getViewName", 
    "registerStates", 
    "registerTransitions", 
    "showInfoPage", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BATTLEROYALE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE_BROWSER_VIEW", 
    "BATTLE_ROYALE_PRIME_TIME", 
    "BR_BATTLE_RESULTS", 
    "BR_HANGAR_VIEW", 
    "BR_PROGRESSION", 
    "BR_TOURNAMENT_BATTLE_QUEUE", 
    "HANGAR_VEH_INFO_VIEW", 
    "VEH_MODULES_CONFIGURATOR_CMP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_isBattleRoyaleMode", 
    "battleRoyaleController", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState._isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "NAVIGATION_BUTTONS", 
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onExited", 
    "battleRoyaleController", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Matchmaker and Matchmaking

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.HijackTransition"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.HijackTransition"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getBrCommanderSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Crew and Skills, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStpCoinsPerPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, place)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getTournamentBannerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getVehicleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Vehicles

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isBattlePassAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isInRandomSquadSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectRoyaleBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectSubModeBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSubModeID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.setDefaultHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Hangar and Garage

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.showIntroVideo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

### battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

### battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

### battle_royale.gui.impl.lobby.views.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.LobbyStateDescription"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.PostBattleResultsStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.R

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

### battle_royale.gui.impl.lobby.views.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SFViewLobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SFViewLobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.TransitionType._member_type_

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
  "owner_class": "battle_royale.gui.impl.lobby.views.states.TransitionType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.views.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.ViewLobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.states.ViewLobbyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lsm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.states.showInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.states - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleTournamentQueueState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.getMachine (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.serializeParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.makeTransition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.getViewKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.registerStates (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.compareParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.goTo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.goBack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.addGuardTransition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState.parentOf (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.ViewLobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.ViewLobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.ViewLobbyState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState._isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState.registerStates (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleModeState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleVehicleInfoState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.TransitionType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.TransitionType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyalePrimeTimeState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.serializeParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState.getViewKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._onExited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleBattleResultsState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.SFViewLobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SFViewLobbyState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleHangarState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.HijackTransition - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.HijackTransition.execute (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.HijackTransition - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.HijackTransition.getPriority (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.BattleRoyaleProgressionState._onExited (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.states.LobbyStateDescription - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.states.LobbyStateDescription.Info (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.states.BATTLEROYALE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)