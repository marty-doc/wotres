# gui.impl.lobby.mode_selector.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.states
- **Objects:** 91
- **Updated:** 2026-12-02 11:12:43

## Objects

### gui.impl.lobby.mode_selector.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleSessionState", 
    "BattleSessionView", 
    "EntryState", 
    "GuiImplViewLobbyState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "ModeSelectorState", 
    "ModeSelectorView", 
    "R", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "g_eventDispatcher", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionState"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattleSessionView__clanClickedHandler", 
    "_BattleSessionView__externalLinks", 
    "_BattleSessionView__globalMapClickedHandler", 
    "_BattleSessionView__lobbyContext", 
    "_BattleSessionView__onServerSettingsChanged", 
    "_BattleSessionView__openUrl", 
    "_BattleSessionView__tournamentsClickedHandler", 
    "_BattleSessionView__updateMenuItems", 
    "_BattleSessionView__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__clanClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__globalMapClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__openUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__tournamentsClickedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateMenuItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.BattleSessionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.BattleSessionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.BattleSessionView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.EntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getBackNavigationDescription", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.EntryState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.EntryState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.EntryState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.EntryState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState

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

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState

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

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyStateDescription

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

### gui.impl.lobby.mode_selector.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.LobbyStateDescription"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.LobbyStateFlags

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

### gui.impl.lobby.mode_selector.states.ModeSelectorState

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
    "goTo", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ModeSelectorView__appLoader", 
    "_ModeSelectorView__dataProviderListChangeHandler", 
    "_ModeSelectorView__gui", 
    "_ModeSelectorView__handleEscape", 
    "_ModeSelectorView__handleHeaderNavigation", 
    "_ModeSelectorView__infoClickHandler", 
    "_ModeSelectorView__itemClickHandler", 
    "_ModeSelectorView__lobbyContext", 
    "_ModeSelectorView__onExternalBackgroundAlphaChange", 
    "_ModeSelectorView__restoreGraphics", 
    "_ModeSelectorView__showMapSelectionClickHandler", 
    "_ModeSelectorView__showWidgetsClickHandler", 
    "_ModeSelectorView__updateClickProcessing", 
    "_ModeSelectorView__updateContentVisibility", 
    "_ModeSelectorView__updateViewModel", 
    "_ModeSelectorView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_areWidgetsVisible", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "close", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "inputManager", 
    "layoutID", 
    "refresh", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__infoClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__itemClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__restoreGraphics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Graphics and Rendering, Store and Purchases

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateClickProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateContentVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.inputManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.impl.lobby.mode_selector.states.ModeSelectorView.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ModeSelectorView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.states.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.R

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

### gui.impl.lobby.mode_selector.states.StateFlags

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

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState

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

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.SubScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.SubScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.states.SubScopeTopLayerState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.ViewKey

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

### gui.impl.lobby.mode_selector.states.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.states.EntryState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.EntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.EntryState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.EntryState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.EntryState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.EntryState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.inputManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.close (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__infoClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateClickProcessing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__itemClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__restoreGraphics (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__updateContentVisibility (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__handleEscape (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView.refresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorState.goTo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.ModeSelectorState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.ModeSelectorState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.BattleSessionState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionState._onExited (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.getMachine (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.registerStates (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.compareParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.goTo (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.goBack (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState.parentOf (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.LobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.LobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.states.BattleSessionView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__openUrl (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._getEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__clanClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__tournamentsClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__updateMenuItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.BattleSessionView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.BattleSessionView._BattleSessionView__globalMapClickedHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.mode_selector.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)