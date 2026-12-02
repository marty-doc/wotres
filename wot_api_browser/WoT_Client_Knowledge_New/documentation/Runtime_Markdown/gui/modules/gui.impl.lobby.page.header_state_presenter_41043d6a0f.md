# gui.impl.lobby.page.header_state_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.header_state_presenter
- **Objects:** 64
- **Updated:** 2026-12-02 11:12:47

## Objects

### gui.impl.lobby.page.header_state_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/header_state_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CallableDelayer", 
    "HeaderStateModel", 
    "HeaderStatePresenter", 
    "HeaderType", 
    "IRoutableView", 
    "LobbyStateFlags", 
    "Router", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "getLobbyStateMachine", 
    "logging", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.CallableDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.header_state_presenter.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.header_state_presenter.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.header_state_presenter.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.header_state_presenter.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getFeatures", 
    "getFeaturesType", 
    "getRouterType", 
    "router", 
    "setFeatures"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeaturesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStateModel.setFeatures

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStateModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HeaderStatePresenter__onStateChanged", 
    "_HeaderStatePresenter__processRouteChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "getRouterModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "HANGAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.HeaderType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.HeaderType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.IRoutableView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.LobbyStateFlags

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

### gui.impl.lobby.page.header_state_presenter.Router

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._Router__navigateBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._Router__navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, navigationInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._Router__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._decodeJsonParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jsonParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._decodeStateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, route)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._encodeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._encodeRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.header_state_presenter.Router.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router.routePrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.Router.setRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateId, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.Router"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.header_state_presenter.ViewComponent"
}

### gui.impl.lobby.page.header_state_presenter._logger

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

### gui.impl.lobby.page.header_state_presenter.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.page.header_state_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.header_state_presenter.partial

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

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel.setFeatures (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeatures (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_PROPERTY** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel.router (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.HeaderStateModel - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStateModel.getFeaturesType (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router.fini (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router.setRoute (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._encodeRoute (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._decodeStateId (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._Router__navigateBack (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._encodeParams (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_PROPERTY** -> gui.impl.lobby.page.header_state_presenter.Router.routePrefix (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._decodeJsonParams (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router.init (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._Router__navigateTo (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.Router - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.Router._Router__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.page.header_state_presenter.HeaderType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderType - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.CallableDelayer.clear (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.header_state_presenter.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._HeaderStatePresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.header_state_presenter.HeaderStatePresenter.getRouterModel (Runtime class dictionary)