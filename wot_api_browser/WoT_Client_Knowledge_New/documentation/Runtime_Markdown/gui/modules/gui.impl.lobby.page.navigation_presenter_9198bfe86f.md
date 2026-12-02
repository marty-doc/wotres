# gui.impl.lobby.page.navigation_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.navigation_presenter
- **Objects:** 76
- **Updated:** 2026-12-02 11:12:48

## Objects

### gui.impl.lobby.page.navigation_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/navigation_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ButtonType", 
    "CallableDelayer", 
    "EventsHandler", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "NavigationBarInfoButton", 
    "NavigationBarModel", 
    "NavigationPresenter", 
    "ViewComponent", 
    "_INFO_ACTION_INDEX_KEY", 
    "_NAVIGATION_ACTION_TARGET_KEY", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "getLobbyStateMachine", 
    "logging", 
    "partial", 
    "showHangar", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DROP_LIST", 
    "INFO", 
    "QUESTION", 
    "VIDEO", 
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

### gui.impl.lobby.page.navigation_presenter.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ButtonType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.CallableDelayer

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

### gui.impl.lobby.page.navigation_presenter.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.navigation_presenter.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.navigation_presenter.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.page.navigation_presenter.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.impl.lobby.page.navigation_presenter.EventsHandler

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

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.page.navigation_presenter.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.page.navigation_presenter.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.page.navigation_presenter.LobbyStateDescription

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

### gui.impl.lobby.page.navigation_presenter.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.LobbyStateFlags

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

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "getType", 
    "setLabel", 
    "setTooltipBody", 
    "setTooltipHeader", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BACK_NAVIGATION", 
    "GARAGE_NAVIGATION", 
    "_initialize", 
    "getBackNavigationAllowed", 
    "getBackNavigationDescription", 
    "getInfoButtons", 
    "getInfoButtonsType", 
    "getPageTitle", 
    "onInfoAction", 
    "onNavigate", 
    "setBackNavigationAllowed", 
    "setBackNavigationDescription", 
    "setInfoButtons", 
    "setPageTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtonsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getPageTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setInfoButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setPageTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationBarModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_NavigationPresenter__DESC_TO_BUTTON_TYPE", 
    "_NavigationPresenter__onInfoAction", 
    "_NavigationPresenter__onNavigate", 
    "_NavigationPresenter__processRouteChange", 
    "_NavigationPresenter__routeChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onInfoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, infoAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, navigationAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__processRouteChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__routeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.navigation_presenter.NavigationPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.NavigationPresenter"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.ViewComponent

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

### gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.navigation_presenter.ViewComponent"
}

### gui.impl.lobby.page.navigation_presenter._INFO_ACTION_INDEX_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

index

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter._NAVIGATION_ACTION_TARGET_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

name

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter._logger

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

### gui.impl.lobby.page.navigation_presenter.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### gui.impl.lobby.page.navigation_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.page.navigation_presenter.partial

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

### gui.impl.lobby.page.navigation_presenter.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.page.navigation_presenter.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setInfoButtons (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getPageTitle (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setBackNavigationAllowed (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.setPageTitle (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtons (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getBackNavigationAllowed (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarModel - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarModel.getInfoButtonsType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton._initialize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setLabel (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getLabel (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.getTooltipBody (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationBarInfoButton.setType (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.CallableDelayer - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.CallableDelayer.clear (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__routeChanged (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onInfoAction (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.NavigationPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.NavigationPresenter._NavigationPresenter__processRouteChange (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.ButtonType - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.navigation_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.page.navigation_presenter.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.page.navigation_presenter.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.navigation_presenter.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.page.navigation_presenter.LobbyStateDescription.Info (Runtime class dictionary)