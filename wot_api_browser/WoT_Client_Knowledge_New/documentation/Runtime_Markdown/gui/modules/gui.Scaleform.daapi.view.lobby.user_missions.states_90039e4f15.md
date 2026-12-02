# gui.Scaleform.daapi.view.lobby.user_missions.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.user_missions.states
- **Objects:** 119
- **Updated:** 2026-12-02 11:02:21

## Objects

### gui.Scaleform.daapi.view.lobby.user_missions.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/user_missions/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ChallengesMissions", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "IGuiLoader", 
    "InfoPageModel", 
    "InfoPageView", 
    "LobbyState", 
    "LobbyStateDescription", 
    "MISSION_TABS", 
    "R", 
    "SFViewLobbyState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "TabId", 
    "TransitionType", 
    "UserMissionsEvent", 
    "UserMissionsState", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "_BasicMissionTab", 
    "_ChallengeMissionTab", 
    "_CommonMissionTab", 
    "_EntryState", 
    "_onMoreInfoRequested", 
    "absolute_import", 
    "backport", 
    "createContentData", 
    "dependency", 
    "first", 
    "g_eventBus", 
    "getChallengesInfoUrl", 
    "getInfoWindowProc", 
    "getNavigationDescriptionSafe", 
    "getSettings", 
    "registerStates", 
    "registerTransitions", 
    "setSettings", 
    "showBrowserOverlayView"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.ChallengesMissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler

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

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIsWeeklySectionAvailable", 
    "getRerollInterval", 
    "getStandardBlockPlugin", 
    "onClose", 
    "setIsWeeklySectionAvailable", 
    "setRerollInterval", 
    "setStandardBlockPlugin"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getIsWeeklySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getRerollInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getStandardBlockPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setIsWeeklySectionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setRerollInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setStandardBlockPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoading", 
    "_onViewClose", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.StateFlags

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.TabId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.TabId._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.TabId"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_UserMissionsState__findChildState", 
    "_UserMissionsState__onTabChanged", 
    "_getListeners", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getBackNavigationDescription", 
    "goTo", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._UserMissionsState__findChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._UserMissionsState__onTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.user_missions.states.ViewKey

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

### gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_STATE_DESCR", 
    "STATE_ID", 
    "TAB_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LOBBY_STATE_DESCR", 
    "STATE_ID", 
    "TAB_ID", 
    "_ChallengeMissionTab__guiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LOBBY_STATE_DESCR", 
    "STATE_ID", 
    "TAB_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState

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

### gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState"
}

### gui.Scaleform.daapi.view.lobby.user_missions.states._onMoreInfoRequested

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.user_missions.states.createContentData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.getChallengesInfoUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.getInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.getNavigationDescriptionSafe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.setSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.user_missions.states.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getRerollInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setRerollInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setIsWeeklySectionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getIsWeeklySectionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.setStandardBlockPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageModel.getStandardBlockPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._CommonMissionTab._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.ChallengesMissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getMachine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.compareParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.goBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState.parentOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._onViewClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._getChildComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.InfoPageView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.TabId - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.TabId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.TabId._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._EntryState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._ChallengeMissionTab._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states._BasicMissionTab._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._UserMissionsState__onTabChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.compareParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._UserMissionsState__findChildState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.UserMissionsEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.user_missions.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.user_missions.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)