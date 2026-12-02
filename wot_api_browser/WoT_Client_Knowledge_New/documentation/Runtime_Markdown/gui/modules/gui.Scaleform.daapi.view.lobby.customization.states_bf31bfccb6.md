# gui.Scaleform.daapi.view.lobby.customization.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.states
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:15

## Objects

### gui.Scaleform.daapi.view.lobby.customization.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "AsyncReturn", 
    "BigWorld", 
    "BrokenPromiseError", 
    "ClientSelectableCameraObject", 
    "CustomizationCartState", 
    "CustomizationState", 
    "DialogButtons", 
    "EVENT_BUS_SCOPE", 
    "EventsHandler", 
    "GuardTransition", 
    "GuiImplViewLoadParams", 
    "GuiImplViewLobbyState", 
    "IAppLoader", 
    "ICustomizationService", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "LoadGuiImplViewEvent", 
    "LobbyState", 
    "LobbyStateDescription", 
    "NavigationEvent", 
    "NavigationTransition", 
    "ProgressiveItemsState", 
    "R", 
    "ResPureDialogBuilder", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "SubScopeTopLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TopScopeTopLayerState", 
    "UntrackedState", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewKeyDynamic", 
    "Waiting", 
    "WeakMethodProxy", 
    "_ConfirmLeaveState", 
    "_CustomizationEditState", 
    "_CustomizationMidState", 
    "_CustomizationTopState", 
    "_CustomizationTransition", 
    "_ExitState", 
    "_ExitTransition", 
    "_LoadingState", 
    "_MainState", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "backport", 
    "dependency", 
    "dialogs", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "showHangar", 
    "typing", 
    "visitor", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState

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
    "_getViewLoadCtx", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "STATE_ID", 
    "_CustomizationState__CAMERA_NAME", 
    "_CustomizationState__ENVIRONMENT_NAME", 
    "_CustomizationState__c11n", 
    "_CustomizationState__hangarSpace", 
    "_CustomizationState__onSpaceChanged", 
    "_CustomizationState__showHangar", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getEvents", 
    "_getListeners", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "makeTransition", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__showHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler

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

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition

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

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.scope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.viewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState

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

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader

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

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Camera and View, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LoadGuiImplViewEvent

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

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState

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

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription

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

### gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription"
}

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent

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

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition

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

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState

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
    "_getViewLoadCtx", 
    "_onExited", 
    "getNavigationDescription", 
    "goTo"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.R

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

### gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.PureDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState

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

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.StateFlags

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfig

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState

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

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState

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

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState"
}

### gui.Scaleform.daapi.view.lobby.customization.states.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.customization.states.ViewKey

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

### gui.Scaleform.daapi.view.lobby.customization.states.ViewKeyDynamic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View.ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states.Waiting"
}

### gui.Scaleform.daapi.view.lobby.customization.states.WeakMethodProxy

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

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_ConfirmLeaveState__c11n", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState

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
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "_CustomizationMidState__shouldRedirectToExit", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "mustConfirmExit", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._CustomizationMidState__shouldRedirectToExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.mustConfirmExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CustomizationTransition__itemsCache", 
    "_CustomizationTransition__lobbyContext", 
    "_Node__counter", 
    "execute"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.NavigationTransition"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitState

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
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ExitState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ExitState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "_LoadingState__goToMain", 
    "_LoadingState__hangarSpace", 
    "_LoadingState__onSpaceChanged", 
    "_LoadingState__onVehicleChanged", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getEvents", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__goToMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._LoadingState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_MainState__CAMERA_NAME", 
    "_MainState__GUN_PITCH_ANGLE", 
    "_MainState__RESTRICTED_EVENTS", 
    "_MainState__TURRET_YAW_ANGLE", 
    "_MainState__c11n", 
    "_MainState__cleanup", 
    "_MainState__confirmatorWrapper", 
    "_MainState__handleRestrictedEvent", 
    "_MainState__hangarSpace", 
    "_MainState__lobbyContext", 
    "_MainState__setupTankTransformation", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getRestrictions", 
    "_onEntered", 
    "_onExited", 
    "_onViewExternallyDestroyed", 
    "getBackNavigationDescription", 
    "getNavigationDescription", 
    "mustConfirmExit", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__cleanup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__confirmatorWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__handleRestrictedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__setupTankTransformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.mustConfirmExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._MainState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.states._MainState"
}

### gui.Scaleform.daapi.view.lobby.customization.states._logger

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

### gui.Scaleform.daapi.view.lobby.customization.states.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.states.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.states.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.partial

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

### gui.Scaleform.daapi.view.lobby.customization.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.customization.states.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.states.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__cleanup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__setupTankTransformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__handleRestrictedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._MainState__confirmatorWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState.mustConfirmExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._MainState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._MainState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTopState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.NavigationTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ViewKeyDynamic - **INHERITS** -> gui.Scaleform.framework.entities.View.ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ProgressiveItemsState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.PureDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ResPureDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.LoadGuiImplViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationCartState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ExitState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ExitState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._CustomizationMidState__shouldRedirectToExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.mustConfirmExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationMidState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ExitTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getMachine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.compareParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.goBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState.parentOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition - **INHERITS** -> gui.lobby_state_machine.transitions.ConditionalTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.GuardTransition.getPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__onSpaceChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._CustomizationState__showHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.CustomizationState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__goToMain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._LoadingState__onSpaceChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._LoadingState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._LoadingState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.state (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ClientSelectableCameraObject.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition - **INHERITS** -> gui.lobby_state_machine.transitions.NavigationTransition (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationTransition.execute (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.UntrackedState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState.waitForResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._ConfirmLeaveState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states._CustomizationEditState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)