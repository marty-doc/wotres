# gui.impl.lobby.maps_training.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.states
- **Objects:** 162
- **Updated:** 2026-12-02 11:12:36

## Objects

### gui.impl.lobby.maps_training.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BattleQueueContainerState", 
    "EntryState", 
    "GuiImplViewLobbyState", 
    "HijackTransition", 
    "IMapsTrainingController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MapsTrainingBattleResultsState", 
    "MapsTrainingQueueState", 
    "MapsTrainingQueueView", 
    "MapsTrainingSound", 
    "MapsTrainingState", 
    "MapsTrainingView", 
    "PostBattleResultsStateMixin", 
    "R", 
    "ScopeTemplates", 
    "SelectedState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "WWISE", 
    "WeakMethodProxy", 
    "backport", 
    "dependency", 
    "getCurrentTimestamp", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.BattleQueueContainerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_BattleQueueContainerState__preventTransitionCheck", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "prbDispatcher", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.BattleQueueContainerState._BattleQueueContainerState__preventTransitionCheck

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.BattleQueueContainerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.BattleQueueContainerState.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.BattleQueueContainerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.BattleQueueContainerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.BattleQueueContainerState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.EntryState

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
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.EntryState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.GuiImplViewLobbyState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.HijackTransition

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.HijackTransition"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.HijackTransition"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_training.states.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.LobbyState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.maps_training.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyStateDescription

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.LobbyStateDescription"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.LobbyStateFlags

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState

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
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_MapsTrainingQueueView__createTime", 
    "_MapsTrainingQueueView__onArenaCreated", 
    "_MapsTrainingQueueView__onMenu", 
    "_MapsTrainingQueueView__onQuitButtonClick", 
    "_MapsTrainingQueueView__onShowNextTipClick", 
    "_MapsTrainingQueueView__onShowPrevTipClick", 
    "_MapsTrainingQueueView__queueCallback", 
    "_MapsTrainingQueueView__requestQueueInfo", 
    "_MapsTrainingQueueView__status", 
    "_MapsTrainingQueueView__stopUpdateScreen", 
    "_MapsTrainingQueueView__timerCallback", 
    "_MapsTrainingQueueView__tipNum", 
    "_MapsTrainingQueueView__updateTimer", 
    "_QUEUE_INFO_PARAMS_COUNT", 
    "_REQUEST_QUEUE_INFO_TIMEOUT", 
    "_TIPS_OF_ALL", 
    "_WAIT_TIME_AVG", 
    "_WAIT_TIME_LONG", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_removeListeners", 
    "itemsCache", 
    "mapsTrainingController", 
    "prbEntity"
  ], 
  "bases": [
    "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onQuitButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onShowNextTipClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onShowPrevTipClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__requestQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__stopUpdateScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### gui.impl.lobby.maps_training.states.MapsTrainingQueueView.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "COMPLETE_ITEM", 
    "ENTER_EVENT", 
    "EXIT_EVENT", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "HANGAR_GROUP", 
    "HANGAR_STATE", 
    "MAP_CHOICE_ENTER", 
    "MAP_CHOICE_EXIT", 
    "onSelectedMap"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingSound.onSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingSound"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_MapsTrainingState__mapsTrainingCtrl", 
    "_MapsTrainingState__shouldHijack", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState._MapsTrainingState__shouldHijack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_DEFAULT_MAP_DIFFICULTY", 
    "_DISABLED_MAP_GROUP_ID", 
    "_MAX_MAP_DIFFICULTY", 
    "_MEDIUM_TANK_OFFSET", 
    "_MapsTrainingView__account", 
    "_MapsTrainingView__blur", 
    "_MapsTrainingView__blurRectId", 
    "_MapsTrainingView__checkCamera", 
    "_MapsTrainingView__clickInfoHandler", 
    "_MapsTrainingView__createPointModel", 
    "_MapsTrainingView__ctxShowAnimation", 
    "_MapsTrainingView__ctxSide", 
    "_MapsTrainingView__ctxVehicleType", 
    "_MapsTrainingView__fillBonusArray", 
    "_MapsTrainingView__fillData", 
    "_MapsTrainingView__filterChangeHandler", 
    "_MapsTrainingView__finalizationInProgress", 
    "_MapsTrainingView__getRewards", 
    "_MapsTrainingView__getScenarioConfig", 
    "_MapsTrainingView__getTargets", 
    "_MapsTrainingView__getVehicleForScenario", 
    "_MapsTrainingView__initFromCtx", 
    "_MapsTrainingView__isDataLoaded", 
    "_MapsTrainingView__mapsConfig", 
    "_MapsTrainingView__markerPosOffset", 
    "_MapsTrainingView__onBack", 
    "_MapsTrainingView__onBlurRectUpdated", 
    "_MapsTrainingView__onClose", 
    "_MapsTrainingView__onNavigationChanged", 
    "_MapsTrainingView__onPreviewVehicleChangeStarted", 
    "_MapsTrainingView__onPreviewVehicleChanged", 
    "_MapsTrainingView__onScenarioSelect", 
    "_MapsTrainingView__onSelect", 
    "_MapsTrainingView__packer", 
    "_MapsTrainingView__preferences", 
    "_MapsTrainingView__selectScenario", 
    "_MapsTrainingView__selectedMap", 
    "_MapsTrainingView__selectedScenario", 
    "_MapsTrainingView__switchCamera", 
    "_MapsTrainingView__tick", 
    "_MapsTrainingView__tickCallback", 
    "_MapsTrainingView__tooltipData", 
    "_MapsTrainingView__updateAllSelections", 
    "_MapsTrainingView__updateMarkerPosition", 
    "_MapsTrainingView__updateMenuItems", 
    "_MapsTrainingView__updateSelectedMap", 
    "_MapsTrainingView__updateSelectedScenario", 
    "_SCENARIO_COUNT", 
    "_TACTICAL_MAPS_CONFIG_PATH", 
    "_UPDATE_TICK_RATE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_removeListeners", 
    "createToolTip", 
    "createToolTipContent", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "mapsTrainingController", 
    "worldToScreenPos"
  ], 
  "bases": [
    "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__checkCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__clickInfoHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__createPointModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pointId, textKeys, isLeft, tooltipImage, position, pointType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__fillBonusArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusArray, bonusesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__fillData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__filterChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, geometryID, stage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getScenarioConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getTargets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scenario)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getVehicleForScenario

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scenario)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__initFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onBlurRectUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onNavigationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedMap)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onPreviewVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onPreviewVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onScenarioSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__selectScenario

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__switchCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateAllSelections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Battle Interface and HUD

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateSelectedScenario

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.MapsTrainingView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.states.MapsTrainingView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.MapsTrainingView.worldToScreenPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.MapsTrainingView"
}

### gui.impl.lobby.maps_training.states.PostBattleResultsStateMixin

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.maps_training.states.SelectedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_SelectedState__mapsTrainingCtrl", 
    "_onEntered", 
    "_onExited", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SelectedState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SelectedState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SelectedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SelectedState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SelectedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SelectedState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SelectedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SelectedState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.StateFlags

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SubScopeSubLayerState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.SubScopeSubLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.TopScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.TopScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.TopScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TransitionType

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.TransitionType._member_type_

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
  "owner_class": "gui.impl.lobby.maps_training.states.TransitionType"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.ViewKey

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.ViewLobbyState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.ViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.states.ViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.WeakMethodProxy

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.maps_training.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState._MapsTrainingState__shouldHijack (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState._onExited (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.maps_training.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.maps_training.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.maps_training.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.ViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.HijackTransition.execute (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.HijackTransition - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.HijackTransition.getPriority (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.states - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.impl.lobby.maps_training.states.SelectedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.SelectedState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SelectedState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SelectedState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SelectedState._onExited (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SelectedState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SelectedState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SelectedState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SelectedState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **INHERITS** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getVehicleForScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onBlurRectUpdated (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateSelectedScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__switchCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onClose (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onScenarioSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onPreviewVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onNavigationChanged (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getScenarioConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__checkCamera (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView.worldToScreenPos (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__tick (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateAllSelections (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateMarkerPosition (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onSelect (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__fillData (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onBack (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__filterChangeHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__createPointModel (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._getEvents (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getRewards (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__updateSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__selectScenario (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__fillBonusArray (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__initFromCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__getTargets (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__onPreviewVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingView._MapsTrainingView__clickInfoHandler (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.reset (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.IMapsTrainingController - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingSound - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingSound - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingSound.onSelectedMap (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingBattleResultsState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **INHERITS** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onArenaCreated (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onShowNextTipClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView.prbEntity (Runtime property descriptor)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__stopUpdateScreen (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__requestQueueInfo (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onQuitButtonClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__updateTimer (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueView._MapsTrainingQueueView__onShowPrevTipClick (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.BattleQueueContainerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.BattleQueueContainerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.BattleQueueContainerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.states.BattleQueueContainerState.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.maps_training.states.BattleQueueContainerState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.BattleQueueContainerState._BattleQueueContainerState__preventTransitionCheck (Runtime class dictionary)
- gui.impl.lobby.maps_training.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState._onExited (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.MapsTrainingQueueState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.MapsTrainingQueueState._onEntered (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.EntryState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.EntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.maps_training.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)