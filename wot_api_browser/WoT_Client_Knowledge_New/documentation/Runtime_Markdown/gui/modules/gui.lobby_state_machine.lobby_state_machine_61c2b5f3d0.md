# gui.lobby_state_machine.lobby_state_machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.lobby_state_machine.lobby_state_machine
- **Objects:** 272
- **Updated:** 2026-12-02 11:14:25

## Objects

### gui.lobby_state_machine.lobby_state_machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/lobby_state_machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "BackNavigationEvent", 
    "EVENT_BUS_SCOPE", 
    "EmptyState", 
    "Event", 
    "EventManager", 
    "EventsHandler", 
    "GuardTransition", 
    "IGuiLoader", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateMachine", 
    "NavigationEvent", 
    "NavigationTransition", 
    "NodeError", 
    "ScopeTemplates", 
    "SimpleScope", 
    "State", 
    "StateFlags", 
    "StateMachine", 
    "StateMachineError", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TopScopeTopLayerState", 
    "TransitionError", 
    "TransitionType", 
    "UntrackedState", 
    "VisibleRouteInfo", 
    "WeakMethodProxy", 
    "WindowLayer", 
    "WulfPackageLayoutAdapter", 
    "_BackNavigationEvent", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_RecordedStates", 
    "_StateClosingObserver", 
    "_StopEvent", 
    "_SubScopeState", 
    "_SubScopeSubLayerEmptyState", 
    "_SubScopeSubLayerFinalState", 
    "_SubScopeTopLayerEmptyState", 
    "_TopScopeState", 
    "_TopScopeTopLayerEmptyState", 
    "_ViewKillingObserver", 
    "_getInitialLeaf", 
    "_logger", 
    "absolute_import", 
    "buildSerializedParamsTopDown", 
    "compareViewKeys", 
    "dependency", 
    "deprecated", 
    "deque", 
    "first", 
    "getNavigationDescriptionSafe", 
    "isDescendantOf", 
    "itervalues", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.BackNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EmptyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventsHandler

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

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.GuardTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.ConditionalTransition"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.GuardTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.GuardTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.GuardTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.GuardTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.lobby_state_machine.lobby_state_machine.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine.LobbyState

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

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription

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

### gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addHistoryRemovableStateSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addNavigationTransitionFromParent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addStateConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addTransitionConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.backNavigationDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.findOwningSubtree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getEmptyStateInSubtreeOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getNonEmptyEnteredStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getUntrackedStateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.removeSubtreePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleRouteInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.NavigationEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.NavigationTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.NavigationTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.NavigationTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.NodeError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.lobby_state_machine.lobby_state_machine.SimpleScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleScope__dependencedScopes", 
    "_SimpleScope__parentScope", 
    "_SimpleScope__scopeType", 
    "_setParentScope", 
    "addDependencedScope", 
    "getRecommendedScopeData", 
    "getScopeType", 
    "isInScope", 
    "isOwnerFor", 
    "searchOwnersFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope._setParentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.addDependencedScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simpleScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.getRecommendedScopeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.getScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.isInScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.isOwnerFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SimpleScope.searchOwnersFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateFlags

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

### gui.lobby_state_machine.lobby_state_machine.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### gui.lobby_state_machine.lobby_state_machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.StateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.StateMachineError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState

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

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState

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

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState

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

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TransitionError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.TransitionType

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

### gui.lobby_state_machine.lobby_state_machine.TransitionType._member_type_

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
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.lobby_state_machine.lobby_state_machine.UntrackedState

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

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.lobby_state_machine.VisibleRouteInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.WeakMethodProxy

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

### gui.lobby_state_machine.lobby_state_machine.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_WulfPackageLayoutAdapter__app", 
    "_WulfPackageLayoutAdapter__eManager", 
    "_WulfPackageLayoutAdapter__isDestroyed", 
    "_WulfPackageLayoutAdapter__key", 
    "_WulfPackageLayoutAdapter__loadID", 
    "_WulfPackageLayoutAdapter__onShowingStatusChanged", 
    "_WulfPackageLayoutAdapter__onStatusChanged", 
    "_WulfPackageLayoutAdapter__onViewLoaded", 
    "_WulfPackageLayoutAdapter__scope", 
    "_WulfPackageLayoutAdapter__settings", 
    "_WulfPackageLayoutAdapter__sfWindow", 
    "_WulfPackageLayoutAdapter__window", 
    "_WulfPackageLayoutAdapter__windowLoad", 
    "alias", 
    "content", 
    "create", 
    "destroy", 
    "getAlias", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "initWindow", 
    "isCreated", 
    "isDisposed", 
    "isViewModal", 
    "key", 
    "layer", 
    "load", 
    "onCreated", 
    "onDispose", 
    "onDisposed", 
    "onWulfViewLoadError", 
    "onWulfViewLoaded", 
    "setEnvironment", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "shoudBeWrapped", 
    "uiImpl", 
    "uniqueName", 
    "validate", 
    "viewScope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.initWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowClass, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Maps and Environment, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.shoudBeWrapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, windowClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Security and Validation

### gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.lobby_state_machine._BackNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._BackNavigationGeneratedNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._NonViewClosingBackNavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.lobby_state_machine.events._BackNavigationEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._RecordedStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_RecordedStates__onWindowStatusChanged", 
    "_getEvents", 
    "clear", 
    "clearCycles", 
    "contains", 
    "getStateWithParamStack", 
    "hasEntries", 
    "peek", 
    "pop", 
    "push", 
    "pushRecordedTransitionSource"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates._RecordedStates__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.lobby_state_machine._RecordedStates._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.clearCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lsm, state, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.contains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.getStateWithParamStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.hasEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.peek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.push

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._RecordedStates.pushRecordedTransitionSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, isTransitioningByBackNavigation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._RecordedStates"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._StopEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._SubScopeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "_onViewExternallyDestroyed"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState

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
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._TopScopeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "SCOPE", 
    "STATE_ID", 
    "_Node__counter"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState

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
    "gui.lobby_state_machine.states.EmptyState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ViewKillingObserver__visibleRouteChanged", 
    "_ViewKillingObserver__windowsWithViewKeys", 
    "clear", 
    "destroyViewsOfExitedStates", 
    "isObservingState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKeys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.destroyViewsOfExitedStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.lobby_state_machine._getInitialLeaf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.lobby_state_machine.lobby_state_machine.buildSerializedParamsTopDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sourceState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.compareViewKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view, stateViewKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deprecated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.lobby_state_machine.deque"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.getNavigationDescriptionSafe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.isDescendantOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node, ancestor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.lobby_state_machine.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._TopScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.State - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StopEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.removeState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.stop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.connect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.disconnect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.post (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.addState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._process (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.start (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine.isRunning (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.StateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.TransitionType - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.TransitionType._member_type_ (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.destroyViewsOfExitedStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._ViewKillingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.getScopeType (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.isInScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SimpleScope._setParentScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerEmptyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine.StateMachineError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._SubScopeSubLayerFinalState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._subscribe (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventsHandler - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventsHandler._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.extend (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.appendleft (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.popleft (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.pop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.remove (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.append (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.reverse (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.count (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.rotate (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.deque - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.deque.extendleft (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition - **INHERITS** -> gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.TransitionError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.NodeError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._BackNavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.BackNavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.lobby_state_machine - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.configure (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.stop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._process (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.post (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.start (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._BackNavigationGeneratedNavigationEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EmptyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._StateClosingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lobby_state_machine.lobby_state_machine.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.peek (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.pushRecordedTransitionSource (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.contains (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.pop (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.push (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.getStateWithParamStack (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.clearCycles (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates.hasEntries (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine._RecordedStates._RecordedStates__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.VisibleRouteInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.Event - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.Event.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EventManager - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.EventManager.hasAnyListener (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.EventManager - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventManager.clear (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.EventManager - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.EventManager.register (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._NonViewClosingBackNavigationEvent - **INHERITS** -> gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine._TopScopeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.lobby_state_machine.IGuiLoader.tutorial (Runtime property descriptor)
- gui.lobby_state_machine.lobby_state_machine.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription - **DECLARES_METHOD** -> gui.lobby_state_machine.lobby_state_machine.LobbyStateDescription.Info (Runtime class dictionary)