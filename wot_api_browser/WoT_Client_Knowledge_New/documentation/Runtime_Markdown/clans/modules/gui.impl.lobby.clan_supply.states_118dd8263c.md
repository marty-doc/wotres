# gui.impl.lobby.clan_supply.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.states
- **Objects:** 39
- **Updated:** 2026-12-02 11:11:05

## Objects

### gui.impl.lobby.clan_supply.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ClanSupplyState", 
    "GuiImplViewLobbyState", 
    "MainView", 
    "R", 
    "ScopeTemplates", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "registerStates", 
    "registerTransitions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.ClanSupplyState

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
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.ClanSupplyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.ClanSupplyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.ClanSupplyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabId, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.ClanSupplyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.ClanSupplyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.ClanSupplyState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__clearPages", 
    "_MainView__currentPage", 
    "_MainView__initPages", 
    "_MainView__isClosingBySelf", 
    "_MainView__itemsCache", 
    "_MainView__onClose", 
    "_MainView__onInfoPageOpen", 
    "_MainView__onSideBarTabChanged", 
    "_MainView__openInfoPage", 
    "_MainView__presenterLoader", 
    "_MainView__settingsCore", 
    "_MainView__tabID2ScreenEventLog", 
    "_MainView__tabID2SidebarLog", 
    "_MainView__tabId", 
    "_MainView__tryShowInfoPage", 
    "_MainView__uiLogger", 
    "_MainView__updateBalance", 
    "_MainView__updateTabs", 
    "_MainView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "switchPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__clearPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__currentPage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__initPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__onInfoPageOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__onSideBarTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__openInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__tryShowInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._MainView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.states.MainView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.clan_supply.states.MainView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView.switchPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.MainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.states.MainView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.ViewKey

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.clan_supply.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.clan_supply.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.states.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__onClose (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__tryShowInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.states.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__clearPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__onInfoPageOpen (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView.switchPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__initPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__onSideBarTabChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.states.MainView._MainView__currentPage (Runtime property descriptor)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.MainView - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.MainView._MainView__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ClanSupplyState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.clan_supply.states.ClanSupplyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.ClanSupplyState.goTo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ClanSupplyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.ClanSupplyState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ClanSupplyState - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.states.ClanSupplyState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.clan_supply.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)