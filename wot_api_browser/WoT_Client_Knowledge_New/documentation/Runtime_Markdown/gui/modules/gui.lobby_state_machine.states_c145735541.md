# gui.lobby_state_machine.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.lobby_state_machine.states
- **Objects:** 221
- **Updated:** 2026-12-02 11:14:27

## Objects

### gui.lobby_state_machine.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_state_machine/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "EMPTY_STATE_ID_ENDING", 
    "EVENT_BUS_SCOPE", 
    "EmptyState", 
    "GuardTransition", 
    "GuiImplViewLoadParams", 
    "GuiImplViewLobbyState", 
    "IGuiLoader", 
    "IntEnum", 
    "LoadGuiImplViewEvent", 
    "LoadViewEvent", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "NavigationEvent", 
    "NavigationTransition", 
    "R", 
    "SFViewLoadParams", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "SimpleScope", 
    "State", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "UNTRACKED_STATE_ID_ENDING", 
    "UntrackedState", 
    "View", 
    "ViewLobbyState", 
    "WeakMethodProxy", 
    "WindowStatus", 
    "WulfPackageLayoutAdapter", 
    "_BackNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_StopTransition", 
    "_SubScopeState", 
    "_SubScopeSubLayerEmptyState", 
    "_SubScopeSubLayerFinalState", 
    "_SubScopeSubLayerUntrackedState", 
    "_SubScopeTopLayerEmptyState", 
    "_SubScopeTopLayerUntrackedState", 
    "_TopScopeState", 
    "_TopScopeTopLayerEmptyState", 
    "_TopScopeTopLayerUntrackedState", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "compareViewKeys", 
    "dependency", 
    "g_eventBus", 
    "getLCA", 
    "getNavigationDescriptionSafe", 
    "isDescendantOf", 
    "isHangarState", 
    "isInHangarState", 
    "itertools", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.EMPTY_STATE_ID_ENDING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

empty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.EVENT_BUS_SCOPE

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

### gui.lobby_state_machine.states.EmptyState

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

### gui.lobby_state_machine.states.GuardTransition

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

### gui.lobby_state_machine.states.GuardTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuardTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuardTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuardTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLoadParams.scope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLoadParams.viewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLoadParams"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLobbyState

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

### gui.lobby_state_machine.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.GuiImplViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader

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

### gui.lobby_state_machine.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.lobby_state_machine.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.lobby_state_machine.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.lobby_state_machine.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.states.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.IntEnum._member_type_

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
  "owner_class": "gui.lobby_state_machine.states.IntEnum"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.lobby_state_machine.states.LoadGuiImplViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.states.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.states.LobbyState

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

### gui.lobby_state_machine.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.lobby_state_machine.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyStateDescription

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

### gui.lobby_state_machine.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.LobbyStateFlags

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

### gui.lobby_state_machine.states.NavigationEvent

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

### gui.lobby_state_machine.states.NavigationTransition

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

### gui.lobby_state_machine.states.NavigationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.NavigationTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.NavigationTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.NavigationTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.R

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

### gui.lobby_state_machine.states.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.SFViewLoadParams"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SFViewLobbyState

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

### gui.lobby_state_machine.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope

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

### gui.lobby_state_machine.states.SimpleScope._setParentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.addDependencedScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simpleScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.getRecommendedScopeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.getScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.isInScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.isOwnerFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SimpleScope.searchOwnersFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SimpleScope"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State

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

### gui.lobby_state_machine.states.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.lobby_state_machine.states.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.State"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.StateFlags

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

### gui.lobby_state_machine.states.SubScopeSubLayerState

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

### gui.lobby_state_machine.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeTopLayerState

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

### gui.lobby_state_machine.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.SubScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.TopScopeTopLayerState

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

### gui.lobby_state_machine.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.TransitionType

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

### gui.lobby_state_machine.states.TransitionType._member_type_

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
  "owner_class": "gui.lobby_state_machine.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.lobby_state_machine.states.UNTRACKED_STATE_ID_ENDING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

untracked

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.UntrackedState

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

### gui.lobby_state_machine.states.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.lobby_state_machine.states.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.lobby_state_machine.states.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.lobby_state_machine.states.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

### gui.lobby_state_machine.states.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.lobby_state_machine.states.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.lobby_state_machine.states.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.lobby_state_machine.states.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.lobby_state_machine.states.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.View"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.ViewLobbyState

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

### gui.lobby_state_machine.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.ViewLobbyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.WeakMethodProxy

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

### gui.lobby_state_machine.states.WindowStatus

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter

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

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.initWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowClass, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Maps and Environment, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.shoudBeWrapped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, windowClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Security and Validation

### gui.lobby_state_machine.states.WulfPackageLayoutAdapter.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_state_machine.states.WulfPackageLayoutAdapter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### gui.lobby_state_machine.states._BackNavigationEvent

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

### gui.lobby_state_machine.states._NonViewClosingBackNavigationEvent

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

### gui.lobby_state_machine.states._StopTransition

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
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._StopTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._StopTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._StopTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._StopTransition"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeState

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

### gui.lobby_state_machine.states._SubScopeSubLayerEmptyState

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

### gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState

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

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerFinalState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._SubScopeTopLayerEmptyState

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

### gui.lobby_state_machine.states._SubScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeTopLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState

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
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._TopScopeState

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

### gui.lobby_state_machine.states._TopScopeTopLayerEmptyState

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

### gui.lobby_state_machine.states._TopScopeTopLayerEmptyState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._TopScopeTopLayerEmptyState"
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState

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
    "gui.lobby_state_machine.states.UntrackedState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.lobby_state_machine.states._logger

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

### gui.lobby_state_machine.states.compareViewKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view, stateViewKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.getLCA

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.getNavigationDescriptionSafe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.isDescendantOf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (node, ancestor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.lobby_state_machine.states.isHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.lobby_state_machine.states.isInHangarState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.lobby_state_machine.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states._TopScopeTopLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._TopScopeTopLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._TopScopeTopLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.addChild (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isSingular (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isInitial (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getHistoryStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isParallel (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.removeTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isCompound (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.exit (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.addChildState (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isHistory (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isAtomic (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.configure (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getInitial (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.removeChildState (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.addTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.clear (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.isFinal (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getChildrenStates (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.removeChild (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getStateID (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.enter (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State.getFlags (Runtime class dictionary)
- gui.lobby_state_machine.states.State - **DECLARES_METHOD** -> gui.lobby_state_machine.states.State._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.lobby_state_machine.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.lobby_state_machine.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.ViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.ViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lobby_state_machine.states.SimpleScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.getScopeType (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.isInScope (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.lobby_state_machine.states.SimpleScope - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SimpleScope._setParentScope (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState - **INHERITS** -> gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeTopLayerUntrackedState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.lobby_state_machine.states.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.lobby_state_machine.states.IntEnum - **DECLARES_METHOD** -> gui.lobby_state_machine.states.IntEnum._member_type_ (Runtime class dictionary)
- gui.lobby_state_machine.states.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.states._StopTransition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.lobby_state_machine.states._StopTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states._StopTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states._StopTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states._StopTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.lobby_state_machine.states.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.NavigationTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.lobby_state_machine.states.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states.NavigationTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states.NavigationTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states.NavigationTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.lobby_state_machine.states._SubScopeSubLayerEmptyState - **INHERITS** -> gui.lobby_state_machine.states.EmptyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerEmptyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerEmptyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.lobby_state_machine.states.LoadGuiImplViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerFinalState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerFinalState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerFinalState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.load (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onShowingStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.key (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.layer (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setEnvironment (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.initWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isDisposed (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.create (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onViewLoaded (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.content (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__onStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter._WulfPackageLayoutAdapter__windowLoad (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getAlias (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.isCreated (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.destroy (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.validate (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.shoudBeWrapped (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.settings (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.alias (Runtime property descriptor)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.WulfPackageLayoutAdapter - **DECLARES_METHOD** -> gui.lobby_state_machine.states.WulfPackageLayoutAdapter.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState - **INHERITS** -> gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._TopScopeTopLayerUntrackedState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.lobby_state_machine.states.GuiImplViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.lobby_state_machine.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.lobby_state_machine.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.lobby_state_machine.states._BackNavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.getMachine (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.registerStates (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.compareParams (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.goTo (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.goBack (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState.parentOf (Runtime class dictionary)
- gui.lobby_state_machine.states.LobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states.GuardTransition - **INHERITS** -> gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.lobby_state_machine.states.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuardTransition.execute (Runtime class dictionary)
- gui.lobby_state_machine.states.GuardTransition - **DECLARES_METHOD** -> gui.lobby_state_machine.states.GuardTransition.getPriority (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState - **INHERITS** -> gui.lobby_state_machine.states.UntrackedState (Runtime class __bases__)
- gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState.getNavigationDescription (Runtime class dictionary)
- gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states._SubScopeSubLayerUntrackedState._PARENT_CLS (Runtime class dictionary)
- gui.lobby_state_machine.states.EmptyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.lobby_state_machine.states.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.setSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.getUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.getParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.isVisible (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.layer (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.setCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.setUniqueName (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View._populate (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.setupContextHints (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.key (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.initSoundManager (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.canBeClosed (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.viewScope (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.isViewModal (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.settings (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.onFocusIn (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.uniqueName (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.alias (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.getCurrentScope (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.soundManager (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.View.uiImpl (Runtime property descriptor)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View._destroy (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.setParentWindow (Runtime class dictionary)
- gui.lobby_state_machine.states.View - **DECLARES_METHOD** -> gui.lobby_state_machine.states.View.getSubContainersSettings (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.UntrackedState.serializeParams (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.UntrackedState.getViewKey (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.UntrackedState._onExited (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.lobby_state_machine.states.UntrackedState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.UntrackedState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.lobby_state_machine.states._TopScopeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.lobby_state_machine.states.TransitionType - **DECLARES_METHOD** -> gui.lobby_state_machine.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.lobby_state_machine.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.lobby_state_machine.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.lobby_state_machine.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.lobby_state_machine.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.lobby_state_machine.states - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.lobby_state_machine.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lobby_state_machine.states - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.lobby_state_machine.states._NonViewClosingBackNavigationEvent - **INHERITS** -> gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.lobby_state_machine.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.lobby_state_machine.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.scale (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.states.IGuiLoader.fini (Runtime class dictionary)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_METHOD** -> gui.lobby_state_machine.states.IGuiLoader.init (Runtime class dictionary)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.lobby_state_machine.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.lobby_state_machine.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.lobby_state_machine.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)