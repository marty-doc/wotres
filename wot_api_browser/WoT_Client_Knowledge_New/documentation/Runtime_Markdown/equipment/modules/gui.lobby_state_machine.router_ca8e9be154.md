# gui.lobby_state_machine.router

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_state_machine.router
- **Objects:** 67
- **Updated:** 2026-12-02 11:14:26

## Objects

### gui.lobby_state_machine.router

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/router.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseStateObserver", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "LobbyState", 
    "NavigationEvent", 
    "Router", 
    "SubstateRouter", 
    "UntrackedState", 
    "_NAVIGATION_PARAMS_KEY", 
    "_NAVIGATION_ROUTE_KEY", 
    "_logger", 
    "absolute_import", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "json", 
    "logging", 
    "resLayoutToStateId", 
    "stateIdToResLayout", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_state_machine.router.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.router.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.router.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.router.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.router.LobbyState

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

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.lobby_state_machine.router.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.lobby_state_machine.router.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.lobby_state_machine.router.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction

### gui.lobby_state_machine.router.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.LobbyState"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.NavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.Router

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Router__navigateBack", 
    "_Router__navigateTo", 
    "_Router__updateModel", 
    "_decodeJsonParams", 
    "_decodeStateId", 
    "_encodeParams", 
    "_encodeRoute", 
    "_getEvents", 
    "fini", 
    "init", 
    "routePrefix", 
    "setRoute"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._Router__navigateBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._Router__navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, navigationInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._Router__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.lobby_state_machine.router.Router._decodeJsonParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._decodeStateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, route)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._encodeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._encodeRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.lobby_state_machine.router.Router.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router.routePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.Router.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateId, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.Router"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.SubstateRouter"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.UntrackedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LOAD_PARAMS_KEY", 
    "_onEntered", 
    "_onExited", 
    "getParamsExitedWith", 
    "getViewKey", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.router.UntrackedState"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.lobby_state_machine.router._NAVIGATION_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

params

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router._NAVIGATION_ROUTE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

route

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.lobby_state_machine.router.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.resLayoutToStateId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.lobby_state_machine.router.stateIdToResLayout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.lobby_state_machine.router.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._subscribe (Runtime class dictionary)
- gui.lobby_state_machine.router.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.router.EventsHandler._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.router.SubstateRouter - **DECLARES_METHOD** -> gui.lobby_state_machine.router.SubstateRouter.fini (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter - **DECLARES_METHOD** -> gui.lobby_state_machine.router.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter - **DECLARES_METHOD** -> gui.lobby_state_machine.router.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.router.SubstateRouter - **DECLARES_METHOD** -> gui.lobby_state_machine.router.SubstateRouter.init (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.router.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.router.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.router.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.router.BaseStateObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.router.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.router.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router.fini (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router.setRoute (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._encodeRoute (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._decodeStateId (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._Router__navigateBack (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._encodeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_PROPERTY** -> gui.lobby_state_machine.router.Router.routePrefix (Runtime property descriptor)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._decodeJsonParams (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router.init (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._Router__navigateTo (Runtime class dictionary)
- gui.lobby_state_machine.router.Router - **DECLARES_METHOD** -> gui.lobby_state_machine.router.Router._Router__updateModel (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.router.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.router.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.router - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lobby_state_machine.router.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.router.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.router - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.router - **IMPORTS** -> json (Runtime module namespace reference)
- gui.lobby_state_machine.router - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.lobby_state_machine.router - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.lobby_state_machine.router.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.router.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.router.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.router.LobbyState._onEntered (Runtime class dictionary)