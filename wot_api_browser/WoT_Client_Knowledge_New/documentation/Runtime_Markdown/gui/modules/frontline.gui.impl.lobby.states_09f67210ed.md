# frontline.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.states
- **Objects:** 324
- **Updated:** 2026-12-02 10:59:14

## Objects

### frontline.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "EditFrontlinePlaylistsState", 
    "FrontlineAllVehiclesState", 
    "FrontlineBattleAbilitiesLoadoutState", 
    "FrontlineConst", 
    "FrontlineHangarAliases", 
    "FrontlineHangarState", 
    "FrontlineLoadoutSectionState", 
    "FrontlineLoadoutState", 
    "FrontlineLoadoutStateBase", 
    "FrontlineModeState", 
    "FrontlinePostBattleResultsState", 
    "FrontlineRootHangarState", 
    "FrontlineShellsLoadoutState", 
    "FrontlineStateIDs", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IBattleResultsService", 
    "IEpicBattleMetaGameController", 
    "IHangarSpace", 
    "ILoadoutController", 
    "InfoPageScrollToSection", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "PostBattleResultsStateMixin", 
    "PostBattleTab", 
    "ProgressionScreenState", 
    "ProgressionScreenView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SystemMessages", 
    "TransitionType", 
    "ViewKey", 
    "WeakMethodProxy", 
    "_", 
    "_BattleAbilitiesLoadoutStatePrototype", 
    "_FinancialReportTab", 
    "_FlLoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_OverviewTab", 
    "_TeamScoreTab", 
    "absolute_import", 
    "backport", 
    "becomeNonPlayerState", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "getViewName", 
    "playlists", 
    "prbDispatcherProperty", 
    "registerStates", 
    "registerTransitions", 
    "showFrontlineInfoWindow", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "STATE_ID", 
    "_EditVehiclePlaylistsState__RESTRICTED_EVENTS", 
    "_EditVehiclePlaylistsState__blurCtrl", 
    "_EditVehiclePlaylistsState__handleRestrictedEvent", 
    "_EditVehiclePlaylistsState__handleSwitchEnableFeature", 
    "_EditVehiclePlaylistsState__hangarSpace", 
    "_EditVehiclePlaylistsState__preventTransition", 
    "_EditVehiclePlaylistsState__soundExtension", 
    "_EditVehiclePlaylistsState__vehiclePlaylistsCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_VEHICLE_PLAYLISTS_BLUR_SETTINGS_KEY", 
    "_getEvents", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__preventTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.FrontlineAllVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineAllVehiclesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_ABILITIES", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineConst._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineConst"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineHangarAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_FrontlineHangarState__appLoader", 
    "_FrontlineHangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineHangarState._FrontlineHangarState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineHangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConfirmationState", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState._getConfirmationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.states.FrontlineLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontlineLoadoutState__loadoutController", 
    "_Node__counter", 
    "_onExited", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutState"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_FrontlineModeState__epicController", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackTransitionCondition", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineModeState._hijackTransitionCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_FrontlinePostBattleResultsState__battleResults", 
    "_FrontlinePostBattleResultsState__getView", 
    "_FrontlinePostBattleResultsState__hangarSpace", 
    "_FrontlinePostBattleResultsState__preventNavigationOutside", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getViewKey", 
    "goTo", 
    "prbDispatcher", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__preventNavigationOutside

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineRootHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineRootHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineRootHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineRootHangarState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineRootHangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### frontline.gui.impl.lobby.states.FrontlineStateIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL_VEHICLES", 
    "BATTLE_ABILITIES", 
    "BATTLE_RESULTS", 
    "FINANCIAL_REPORT", 
    "FRONTLINE", 
    "HANGAR", 
    "LOADOUT_CONFIRM_LEAVE", 
    "OVERVIEW", 
    "PROGRESSION_SCREEN", 
    "ROOT", 
    "TEAM_SCORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.HijackTransition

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.states.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.states.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### frontline.gui.impl.lobby.states.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### frontline.gui.impl.lobby.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### frontline.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### frontline.gui.impl.lobby.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### frontline.gui.impl.lobby.states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.states.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### frontline.gui.impl.lobby.states.InfoPageScrollToSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_SCENARIOS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.states.InfoPageScrollToSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.InfoPageScrollToSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.states.LobbyState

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyStateDescription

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.LobbyStateFlags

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.PostBattleResultsStateMixin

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

### frontline.gui.impl.lobby.states.PostBattleTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PostBattleTab__hangarSpace", 
    "_onEntered", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.PostBattleTab._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.PostBattleTab.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.PostBattleTab.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.PostBattleTab"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states.ProgressionScreenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_ProgressionScreenState__openInfoView", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenState._ProgressionScreenState__openInfoView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenState"
}

### frontline.gui.impl.lobby.states.ProgressionScreenState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionScreenView__checkHasNewRewards", 
    "_ProgressionScreenView__epicController", 
    "_ProgressionScreenView__frontlineLevel", 
    "_ProgressionScreenView__frontlineProgress", 
    "_ProgressionScreenView__isMaxLevel", 
    "_ProgressionScreenView__levelUpXp", 
    "_ProgressionScreenView__newRewardsCount", 
    "_ProgressionScreenView__onClaimRewards", 
    "_ProgressionScreenView__onClose", 
    "_ProgressionScreenView__onEpicUpdated", 
    "_ProgressionScreenView__onGameModeStatusChange", 
    "_ProgressionScreenView__rewardsSelectionWindow", 
    "_ProgressionScreenView__tooltipItems", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_fillTiersSection", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateFrontlineState", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__isMaxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__levelUpXp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__newRewardsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClaimRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

**Additional Topics:** Progression and Economy

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onEpicUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

**Additional Topics:** Battle Modes and Scenarios

### frontline.gui.impl.lobby.states.ProgressionScreenView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._fillTiersSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView._updateFrontlineState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.ProgressionScreenView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.states.ProgressionScreenView"
}

### frontline.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.states.SFViewLobbyState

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.StateFlags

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SubScopeSubLayerState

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.TransitionType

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.TransitionType._member_type_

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
  "owner_class": "frontline.gui.impl.lobby.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.states.ViewKey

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.WeakMethodProxy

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

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleAbilitiesLoadoutStatePrototype__openInfoView", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype._BattleAbilitiesLoadoutStatePrototype__openInfoView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.states._FinancialReportTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._FinancialReportTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._FinancialReportTab"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._FlLoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._OverviewTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._OverviewTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._OverviewTab"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._TeamScoreTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "frontline.gui.impl.lobby.states.PostBattleTab"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states._TeamScoreTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.states._TeamScoreTab"
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.becomeNonPlayerState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.impl.lobby.states.showFrontlineInfoWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (autoscrollSection=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- frontline.gui.impl.lobby.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states._ - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutStateBase._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states - **IMPORTS** -> gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- frontline.gui.impl.lobby.states.InfoPageScrollToSection - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.states.InfoPageScrollToSection - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.InfoPageScrollToSection._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineAllVehiclesState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineAllVehiclesState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineAllVehiclesState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- frontline.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.HangarState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.HangarState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.HangarState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype._BattleAbilitiesLoadoutStatePrototype__openInfoView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineShellsLoadoutState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineModeState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineModeState._hijackTransitionCondition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineModeState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineModeState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineModeState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineModeState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutSectionStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState._getConfirmationState (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutSectionState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states._FlLoadoutConfirmStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineHangarAliases - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineConst - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineConst - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineConst._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.PostBattleTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.PostBattleTab.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.PostBattleTab.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.PostBattleTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.PostBattleTab._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineHangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineHangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineHangarState._FrontlineHangarState__getView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineHangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineHangarState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineHangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineHangarState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.space (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.destroy (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.isPremium (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.spaceInited (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.spaceID (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.spacePath (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.inited (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IHangarSpace - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineLoadoutState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineLoadoutState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IEpicBattleMetaGameController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- frontline.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.HijackTransition.execute (Runtime class dictionary)
- frontline.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.HijackTransition.getPriority (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState - **INHERITS** -> frontline.gui.impl.lobby.states._BattleAbilitiesLoadoutStatePrototype (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineBattleAbilitiesLoadoutState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states._FinancialReportTab - **INHERITS** -> frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._FinancialReportTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._FinancialReportTab._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.requestResults (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.postResult (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getViewKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.prbDispatcher (Runtime property descriptor)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__getView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.goTo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._FrontlinePostBattleResultsState__preventNavigationOutside (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlinePostBattleResultsState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getRestrictions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleRestrictedEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__handleSwitchEnableFeature (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._EditVehiclePlaylistsState__preventTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.EditFrontlinePlaylistsState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenState._ProgressionScreenState__openInfoView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineStateIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- frontline.gui.impl.lobby.states.TransitionType - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.TransitionType._member_type_ (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- frontline.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ILoadoutController - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ILoadoutController.interactor (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ILoadoutController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ILoadoutController.setInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ILoadoutController - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ILoadoutController.clearInteractor (Runtime class dictionary)
- frontline.gui.impl.lobby.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- frontline.gui.impl.lobby.states.FrontlineRootHangarState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- frontline.gui.impl.lobby.states.FrontlineRootHangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineRootHangarState._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.FrontlineRootHangarState - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.FrontlineRootHangarState._onEntered (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.changeSpace (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.createBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.attachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getAppStateID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.createLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.detachCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.showLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getSpaceID (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.syncCursor (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.destroyLobby (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.init (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.getApp (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.handleKey (Runtime class dictionary)
- frontline.gui.impl.lobby.states.IAppLoader - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.IAppLoader.destroyBattle (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- frontline.gui.impl.lobby.states._TeamScoreTab - **INHERITS** -> frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._TeamScoreTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._TeamScoreTab._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states._OverviewTab - **INHERITS** -> frontline.gui.impl.lobby.states.PostBattleTab (Runtime class __bases__)
- frontline.gui.impl.lobby.states._OverviewTab - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states._OverviewTab._PARENT_CLS (Runtime class dictionary)
- frontline.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClaimRewards (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView.getTooltipData (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._fillTiersSection (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__isMaxLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._updateFrontlineState (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._fillModel (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onEpicUpdated (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineLevel (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__frontlineProgress (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__levelUpXp (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__onGameModeStatusChange (Runtime class dictionary)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__newRewardsCount (Runtime property descriptor)
- frontline.gui.impl.lobby.states.ProgressionScreenView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.states.ProgressionScreenView._ProgressionScreenView__checkHasNewRewards (Runtime class dictionary)