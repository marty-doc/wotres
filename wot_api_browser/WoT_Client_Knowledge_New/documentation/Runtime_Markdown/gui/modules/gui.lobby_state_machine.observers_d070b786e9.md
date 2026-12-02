# gui.lobby_state_machine.observers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.lobby_state_machine.observers
- **Objects:** 127
- **Updated:** 2026-12-02 11:14:26

## Objects

### gui.lobby_state_machine.observers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/observers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseStateObserver", 
    "CallableDelayer", 
    "IGuiLoader", 
    "LobbyState", 
    "NavigationEvent", 
    "State", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "UntrackedState", 
    "WindowStatus", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_RecordedStates", 
    "_StateClosingObserver", 
    "_SubScopeTopLayerEmptyState", 
    "_TopScopeTopLayerEmptyState", 
    "_ViewKillingObserver", 
    "_logger", 
    "absolute_import", 
    "compareViewKeys", 
    "delayUntilParentWindowReady", 
    "dependency", 
    "first", 
    "isDescendantOf", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.CallableDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.lobby_state_machine.observers.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.lobby_state_machine.observers.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.lobby_state_machine.observers.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.lobby_state_machine.observers.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Equipment and Consumables, Python API and Object Model

### gui.lobby_state_machine.observers.IGuiLoader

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

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.observers.IGuiLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.lobby_state_machine.observers.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.lobby_state_machine.observers.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.lobby_state_machine.observers.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.LobbyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.NavigationEvent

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.lobby_state_machine.observers.State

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.lobby_state_machine.observers.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.State"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeSubLayerState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeSubLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeTopLayerState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeTopLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeTopLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.SubScopeTopLayerState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.UntrackedState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers.UntrackedState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.lobby_state_machine.observers.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.lobby_state_machine.observers._BackNavigationGeneratedNavigationEvent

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.lobby_state_machine.observers._RecordedStates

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates._RecordedStates__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.lobby_state_machine.observers._RecordedStates._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.lobby_state_machine.observers._RecordedStates.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.clearCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lsm, state, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.contains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.getStateWithParamStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.hasEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.peek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.push

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._RecordedStates.pushRecordedTransitionSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, isTransitioningByBackNavigation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._RecordedStates"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._StateClosingObserver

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

### gui.lobby_state_machine.observers._StateClosingObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._StateClosingObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._StateClosingObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._StateClosingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._ViewKillingObserver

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

### gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKeys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

### gui.lobby_state_machine.observers._ViewKillingObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._ViewKillingObserver.destroyViewsOfExitedStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._ViewKillingObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._ViewKillingObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.observers._ViewKillingObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.lobby_state_machine.observers.compareViewKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view, stateViewKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.lobby_state_machine.observers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.isDescendantOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node, ancestor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.observers.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

## Relationships

- gui.lobby_state_machine.observers.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.observers._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._StateClosingObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._StateClosingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers._StateClosingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._StateClosingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._SubScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._TopScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.observers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.lobby_state_machine.observers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.observers.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.observers.State - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.observers.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers._BackNavigationGeneratedNavigationEvent - **INHERITS** -> gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.observers.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.observers.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.observers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lobby_state_machine.observers.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.observers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.observers._RecordedStates - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.peek (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.pushRecordedTransitionSource (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.contains (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.pop (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.push (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.getStateWithParamStack (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.clearCycles (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates.hasEntries (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates._getEvents (Runtime class dictionary)
- gui.lobby_state_machine.observers._RecordedStates - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._RecordedStates._RecordedStates__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.CallableDelayer - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.lobby_state_machine.observers.CallableDelayer - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.CallableDelayer.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.lobby_state_machine.observers._ViewKillingObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver.destroyViewsOfExitedStates (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__windowsWithViewKeys (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver._ViewKillingObserver__visibleRouteChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers._ViewKillingObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers._ViewKillingObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.observers.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.observers.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.BaseStateObserver.clear (Runtime class dictionary)
- gui.lobby_state_machine.observers.BaseStateObserver - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.lobby_state_machine.observers.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.observers.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.observers.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.observers.IGuiLoader.tutorial (Runtime property descriptor)