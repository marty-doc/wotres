# gui.impl.lobby.account_dashboard.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard.states
- **Objects:** 28
- **Updated:** 2026-12-02 11:10:26

## Objects

### gui.impl.lobby.account_dashboard.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountDashboardState", 
    "AccountDashboardView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardState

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
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_AccountDashboardView__lobbyContext", 
    "_AccountDashboardView__onClose", 
    "_COMMON_SOUND_SPACE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_features", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_wotPlusUILogger", 
    "createPopOverContent", 
    "createToolTipContent", 
    "modelDataControllers", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._AccountDashboardView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.AccountDashboardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.states.AccountDashboardView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.LobbyStateDescription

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.LobbyStateDescription"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.ViewKey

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

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.account_dashboard.states.AccountDashboardState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.AccountDashboardState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView._AccountDashboardView__onClose (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView._onLoading (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_PROPERTY** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView.viewModel (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.AccountDashboardView - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.AccountDashboardView._finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.account_dashboard.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)