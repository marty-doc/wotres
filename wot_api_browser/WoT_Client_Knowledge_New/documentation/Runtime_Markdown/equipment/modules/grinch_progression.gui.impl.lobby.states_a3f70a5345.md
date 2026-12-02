# grinch_progression.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.states
- **Objects:** 111
- **Updated:** 2026-12-02 11:00:37

## Objects

### grinch_progression.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "GrinchBattleResultsState", 
    "GrinchHangarState", 
    "GrinchInfoState", 
    "GrinchModeState", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IGrinchController", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "PostBattleResultsStateMixin", 
    "PostBattleView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WeakMethodProxy", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_focusView", 
    "_getViewLoadCtx", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchHangarState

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

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchHangarState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchInfoState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchInfoState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchInfoState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchInfoState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchInfoState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_GrinchModeState__grinchCtrl", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_isEventPrb", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchModeState._isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GrinchModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GrinchModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HangarState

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

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HijackTransition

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.states.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.states.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyStateDescription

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.LobbyStateFlags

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleResultsStateMixin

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

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_PostBattleView__battleResults", 
    "_PostBattleView__getQuests", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_battleResultsData", 
    "_createScoreModel", 
    "_fillModel", 
    "_fillPlayerModel", 
    "_fillQuests", 
    "_fillScoreList", 
    "_getCommonData", 
    "_getEvents", 
    "_getPlayerData", 
    "_getReusableData", 
    "_getVehicleByPlayerName", 
    "_getVehiclesByTeam", 
    "_iterateTeamsPlayers", 
    "_onClose", 
    "_onLoaded", 
    "_onLoading", 
    "_onSelectedPlayerChange", 
    "_setBattleOverTimestamp", 
    "_setBattleResult", 
    "_setPlayersList", 
    "refreshView", 
    "viewModel"
  ], 
  "bases": [
    "grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._PostBattleView__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._createScoreModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scoringType, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._fillPlayerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerModel, vehicleData, playerSquadIndex, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._fillQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._fillScoreList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, vehicleData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._getCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._getPlayerData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._getReusableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._getVehicleByPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.states.PostBattleView._getVehiclesByTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.states.PostBattleView._iterateTeamsPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._onSelectedPlayerChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._setBattleOverTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._setBattleResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, totalProgressionPointsEarned)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView._setPlayersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView.refreshView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Progression and Economy

### grinch_progression.gui.impl.lobby.states.PostBattleView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.states.PostBattleView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.states.SFViewLobbyState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.StateFlags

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.TransitionType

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.TransitionType._member_type_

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
  "owner_class": "grinch_progression.gui.impl.lobby.states.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### grinch_progression.gui.impl.lobby.states.VIEW_ALIAS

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.ViewKey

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.WeakMethodProxy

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **INHERITS** -> grinch.gui.impl.lobby.post_battle.player_actions_view.PlayerActionsView (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._setBattleOverTimestamp (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._PostBattleView__getQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.states.PostBattleView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._onClose (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._setPlayersList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._fillScoreList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._fillModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getReusableData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._fillQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._onSelectedPlayerChange (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._iterateTeamsPlayers (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getCommonData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._fillPlayerModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._createScoreModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._setBattleResult (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView.refreshView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getVehiclesByTeam (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getPlayerData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._onLoaded (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.PostBattleView - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.PostBattleView._getVehicleByPlayerName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchHangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchHangarState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchHangarState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchHangarState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchHangarState.getNavigationDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.getMachine (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.serializeParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.makeTransition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.getViewKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.registerStates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.compareParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.goTo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.goBack (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.addGuardTransition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState.parentOf (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.LobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyState._onEntered (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchModeState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchModeState.registerStates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchModeState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchModeState._isEventPrb (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchModeState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchModeState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchModeState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchModeState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.TransitionType - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.TransitionType._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchInfoState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchInfoState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchInfoState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchInfoState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchInfoState.getNavigationDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.HangarState.registerStates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.HangarState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.HangarState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.HangarState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.states.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.HijackTransition.execute (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.HijackTransition.getPriority (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SFViewLobbyState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState.goTo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._getViewLoadCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._focusView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.GrinchBattleResultsState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)