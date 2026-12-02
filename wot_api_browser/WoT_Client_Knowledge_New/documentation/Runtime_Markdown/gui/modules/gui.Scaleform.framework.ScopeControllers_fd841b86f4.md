# gui.Scaleform.framework.ScopeControllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.ScopeControllers
- **Objects:** 63
- **Updated:** 2026-12-02 11:03:21

## Objects

### gui.Scaleform.framework.ScopeControllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/ScopeControllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CallableDelayer", 
    "ComponentEvent", 
    "DisposableEntity", 
    "EVENT_BUS_SCOPE", 
    "GlobalScopeController", 
    "ScopeController", 
    "ScopeControllerError", 
    "ScopeTemplates", 
    "SoftException", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "findFirst", 
    "g_eventBus"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.CallableDelayer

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.Scaleform.framework.ScopeControllers.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.Scaleform.framework.ScopeControllers.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.Scaleform.framework.ScopeControllers.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Python API and Object Model

### gui.Scaleform.framework.ScopeControllers.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.ScopeControllers.ComponentEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMPONENT_REGISTERED", 
    "COMPONENT_UNREGISTERED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Entities and Components

### gui.Scaleform.framework.ScopeControllers.DisposableEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_DisposableEntity__changeStateTo", 
    "_DisposableEntity__invalidatePostponedState", 
    "_destroy", 
    "_dispose", 
    "_invalidate", 
    "_needToBeDisposed", 
    "_populate", 
    "create", 
    "destroy", 
    "getState", 
    "isCreated", 
    "isDisposed", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__changeStateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__invalidatePostponedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Security and Validation

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Security and Validation

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._needToBeDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.isCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.isDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.DisposableEntity.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.DisposableEntity"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Security and Validation

### gui.Scaleform.framework.ScopeControllers.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_GlobalScopeController__componentRegisteringHandler", 
    "_GlobalScopeController__componentUnRegisteringHandler", 
    "_GlobalScopeController__removeCustomScope", 
    "_dispose", 
    "_handleViewDispose", 
    "_populate", 
    "addView"
  ], 
  "bases": [
    "gui.Scaleform.framework.ScopeControllers.ScopeController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__removeCustomScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._handleViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.GlobalScopeController.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, addAsGlobal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.GlobalScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_ScopeController__clearLoadingViews", 
    "_ScopeController__clearViewsFrom", 
    "_ScopeController__destroyViews", 
    "_ScopeController__destroyViewsFrom", 
    "_ScopeController__getLoadingViews", 
    "_ScopeController__handleSubControllerDispose", 
    "_ScopeController__removeAllSubControllers", 
    "_ScopeController__removeSubController", 
    "_ScopeController__searchOwnerAndCreateControllerChain", 
    "_dispose", 
    "_getScopeControllerForScope", 
    "_handleViewDispose", 
    "addLoadingView", 
    "addSubController", 
    "addView", 
    "extractScopeFromView", 
    "findViews", 
    "getCurrentType", 
    "getLoadingViewByKey", 
    "getLoadingViewsByScope", 
    "getLoadingViewsByType", 
    "getScopeControllerForScopeType", 
    "getViewByKey", 
    "isViewLoading", 
    "mainView", 
    "removeLoadingView", 
    "removeSubScopeController", 
    "switchMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearLoadingViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearViewsFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, views)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newMainView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViewsFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, views, newMainView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__getLoadingViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__handleSubControllerDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeAllSubControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeSubController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__searchOwnerAndCreateControllerChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._getScopeControllerForScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController._handleViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, addAsGlobal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.addSubController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeController)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, addAsGlobal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.extractScopeFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.findViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getCurrentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByScope

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.getScopeControllerForScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController.getViewByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.isViewLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.mainView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.removeLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeController.removeSubScopeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scopeType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.ScopeController.switchMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.ScopeControllers.ScopeController"
}

### gui.Scaleform.framework.ScopeControllers.ScopeControllerError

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.ScopeControllers.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.ScopeControllers.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.ScopeControllers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- gui.Scaleform.framework.ScopeControllers.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.CallableDelayer.clear (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearViewsFrom (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.findViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getCurrentType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.switchMainView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__clearLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.isViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViewsFrom (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__destroyViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._getScopeControllerForScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__searchOwnerAndCreateControllerChain (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_PROPERTY** -> gui.Scaleform.framework.ScopeControllers.ScopeController.mainView (Runtime property descriptor)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.addSubController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeAllSubControllers (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.removeSubScopeController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__removeSubController (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__handleSubControllerDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getLoadingViewsByScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.extractScopeFromView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getScopeControllerForScopeType (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.getViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController._ScopeController__getLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.ScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **INHERITS** -> gui.Scaleform.framework.ScopeControllers.ScopeController (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._populate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__removeCustomScope (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.GlobalScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._needToBeDisposed (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.getState (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.isDisposed (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.create (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__invalidatePostponedState (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._populate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.isCreated (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._dispose (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._destroy (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.destroy (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity.validate (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.DisposableEntity - **DECLARES_METHOD** -> gui.Scaleform.framework.ScopeControllers.DisposableEntity._DisposableEntity__changeStateTo (Runtime class dictionary)
- gui.Scaleform.framework.ScopeControllers.ComponentEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.ScopeControllerError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.framework.ScopeControllers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.framework.ScopeControllers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)