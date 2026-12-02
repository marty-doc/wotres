# gui.Scaleform.framework.managers.containers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.containers
- **Objects:** 178
- **Updated:** 2026-12-02 11:03:28

## Objects

### gui.Scaleform.framework.managers.containers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/containers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CallableDelayer", 
    "ChainItem", 
    "ContainerManager", 
    "ContainerManagerMeta", 
    "DefaultContainer", 
    "Event", 
    "ExternalCriteria", 
    "GlobalScopeController", 
    "IContainerManager", 
    "LAYER_NAMES", 
    "OrderedDict", 
    "POP_UP_CRITERIA", 
    "PopUpContainer", 
    "SingleViewContainer", 
    "UIFrameworkImpl", 
    "VIEW_SEARCH_CRITERIA", 
    "ViewContainer", 
    "ViewKey", 
    "ViewLoadMode", 
    "WindowLayer", 
    "_ChainManager", 
    "_GlobalViewContainer", 
    "_LoadingChain", 
    "_POPUPS_CONTAINERS", 
    "_VIEW_SEARCH_CRITERIA_HANDLERS", 
    "_ViewCollection", 
    "_logger", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "findFirst", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "partial", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.CallableDelayer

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

### gui.Scaleform.framework.managers.containers.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.Scaleform.framework.managers.containers.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.Scaleform.framework.managers.containers.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### gui.Scaleform.framework.managers.containers.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.CallableDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Python API and Object Model

### gui.Scaleform.framework.managers.containers.ChainItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ContainerManager__addLoadingView", 
    "_ContainerManager__addViewToCache", 
    "_ContainerManager__onViewLoadInit", 
    "_ContainerManager__onViewLoaded", 
    "_ContainerManager__showAndInitializeView", 
    "_dispose", 
    "clear", 
    "closePopUps", 
    "destroyViews", 
    "getContainer", 
    "getView", 
    "getViewByKey", 
    "getVisibleLayers", 
    "hideContainers", 
    "isContainerShown", 
    "isModalViewsIsExists", 
    "isViewAvailable", 
    "isViewCreated", 
    "isViewInCache", 
    "load", 
    "loadChain", 
    "registerViewContainer", 
    "setVisibleLayers", 
    "showContainers", 
    "unregisterViewContainer"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta", 
    "gui.Scaleform.framework.managers.containers.IContainerManager"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addViewToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoadInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, loadParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__showAndInitializeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.closePopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.destroyViews

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.getView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getViewByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.getVisibleLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.hideContainers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.isContainerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.isModalViewsIsExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.isViewInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.loadChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.registerViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManager.setVisibleLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.showContainers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManager.unregisterViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManager"
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "as_bringToFrontS", 
    "as_closePopUpsS", 
    "as_getViewS", 
    "as_getVisibleLayersS", 
    "as_hideContainersS", 
    "as_isContainerShownS", 
    "as_isOnTopS", 
    "as_registerContainerS", 
    "as_setVisibleLayersS", 
    "as_showContainersS", 
    "as_showS", 
    "as_unregisterContainerS", 
    "isModalViewsIsExists"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_bringToFrontS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, windowName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_closePopUpsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getVisibleLayersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_hideContainersS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isContainerShownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isOnTopS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, windowName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_registerContainerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_setVisibleLayersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showContainersS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_unregisterContainerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ContainerManagerMeta.isModalViewsIsExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ContainerManagerMeta"
}

### gui.Scaleform.framework.managers.containers.DefaultContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_onViewCreated", 
    "_setMainView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.SingleViewContainer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.DefaultContainer._onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.DefaultContainer"
}

### gui.Scaleform.framework.managers.containers.DefaultContainer._setMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.DefaultContainer"
}

### gui.Scaleform.framework.managers.containers.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.containers.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.managers.containers.ExternalCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "find"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.ExternalCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ExternalCriteria"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.GlobalScopeController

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

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__removeCustomScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.managers.containers.GlobalScopeController._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.managers.containers.GlobalScopeController._handleViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

### gui.Scaleform.framework.managers.containers.GlobalScopeController._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.Scaleform.framework.managers.containers.GlobalScopeController.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, addAsGlobal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.GlobalScopeController"
}

### gui.Scaleform.framework.managers.containers.IContainerManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "registerViewContainer", 
    "unregisterViewContainer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.IContainerManager.registerViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.IContainerManager"
}

### gui.Scaleform.framework.managers.containers.IContainerManager.unregisterViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.IContainerManager"
}

### gui.Scaleform.framework.managers.containers.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.PopUpContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.SingleViewContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addLoadingView", 
    "_addView", 
    "_setMainView", 
    "clear", 
    "getView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer"
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer"
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer._setMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer"
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer"
}

### gui.Scaleform.framework.managers.containers.SingleViewContainer.getView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.SingleViewContainer"
}

### gui.Scaleform.framework.managers.containers.UIFrameworkImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "VIEW_ALIAS", 
    "VIEW_UNIQUE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA"
}

### gui.Scaleform.framework.managers.containers.ViewContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "_ViewContainer__addViewSubContainers", 
    "_ViewContainer__child", 
    "_ViewContainer__containerManager", 
    "_ViewContainer__findByDictCriteria", 
    "_ViewContainer__findByExCriteria", 
    "_ViewContainer__layer", 
    "_ViewContainer__parentContainer", 
    "_ViewContainer__removeViewSubContainers", 
    "_addLoadingView", 
    "_addLoadingViewEventListeners", 
    "_addView", 
    "_addViewEventListeners", 
    "_loadingViews", 
    "_onLoadingViewDisposed", 
    "_onViewCreated", 
    "_onViewDisposed", 
    "_registerContainer", 
    "_removeLoadingView", 
    "_removeLoadingViewEventListeners", 
    "_removeLoadingViews", 
    "_removeView", 
    "_removeViewEventListeners", 
    "_removeViews", 
    "_unregisterContainer", 
    "_views", 
    "addChildContainer", 
    "addLoadingView", 
    "addView", 
    "clear", 
    "destroy", 
    "findContainer", 
    "findView", 
    "getAllLoadingViews", 
    "getChildContainer", 
    "getLayer", 
    "getParentContainer", 
    "getView", 
    "getViewCount", 
    "isViewCompatible", 
    "removeAllLoadingViews", 
    "removeChildContainer", 
    "removeLoadingSubViews", 
    "removeLoadingView", 
    "removeView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__addViewSubContainers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByDictCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByExCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__removeViewSubContainers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers.ViewContainer._addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._addViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers.ViewContainer._onLoadingViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._registerContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._removeViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers.ViewContainer._removeViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer._unregisterContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addChildContainer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.findContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.findView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getAllLoadingViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getChildContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getParentContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.getViewCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.isViewCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeAllLoadingViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeChildContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingSubViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewContainer.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers.ViewContainer"
}

### gui.Scaleform.framework.managers.containers.ViewKey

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

### gui.Scaleform.framework.managers.containers.ViewLoadMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "PRELOAD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.containers.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.framework.managers.containers._ChainManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addChain", 
    "destroy", 
    "getChainByViewKey", 
    "load", 
    "removeChain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._ChainManager.addChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._ChainManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.managers.containers._ChainManager.getChainByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager"
}

### gui.Scaleform.framework.managers.containers._ChainManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._ChainManager.removeChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ChainManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._GlobalViewContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_registerContainer", 
    "_unregisterContainer"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.ViewContainer"
  ]
}

### gui.Scaleform.framework.managers.containers._GlobalViewContainer._registerContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._GlobalViewContainer"
}

### gui.Scaleform.framework.managers.containers._GlobalViewContainer._unregisterContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._GlobalViewContainer"
}

### gui.Scaleform.framework.managers.containers._LoadingChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_LoadingChain__addViewEventListeners", 
    "_LoadingChain__loadNextView", 
    "_LoadingChain__onViewCreated", 
    "_LoadingChain__onViewDisposed", 
    "_LoadingChain__removeViewEventListeners", 
    "destroy", 
    "getViewByViewKey", 
    "hasIntersectionWith", 
    "isViewInChain", 
    "removeViewByViewKey", 
    "run", 
    "setChainManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__addViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__loadNextView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__removeViewEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.containers._LoadingChain.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.framework.managers.containers._LoadingChain.getViewByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain.hasIntersectionWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.managers.containers._LoadingChain.isViewInChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain.removeViewByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

### gui.Scaleform.framework.managers.containers._LoadingChain.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._LoadingChain.setChainManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainManager)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._LoadingChain"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers._ViewCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_onViewDisposed", 
    "addView", 
    "clear", 
    "destroy", 
    "findViews", 
    "getView", 
    "removeView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.containers._ViewCollection._onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.findViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, comparator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._ViewCollection.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.containers._ViewCollection"
}

### gui.Scaleform.framework.managers.containers._logger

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

### gui.Scaleform.framework.managers.containers.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.framework.managers.containers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.managers.containers.partial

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

- gui.Scaleform.framework.managers.containers.ViewContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByExCriteria (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._registerContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._addViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getParentContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getViewCount (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.addChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__removeViewSubContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__addViewSubContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._ViewContainer__findByDictCriteria (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.findView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._addLoadingViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingSubViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._unregisterContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getLayer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.removeChildContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.isViewCompatible (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.removeAllLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._onLoadingViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.getAllLoadingViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer._removeLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ViewContainer.findContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._GlobalViewContainer._unregisterContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._GlobalViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._GlobalViewContainer._registerContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.UIFrameworkImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.keys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.iteritems (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.update (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.pop (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.popitem (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.copy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.setdefault (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.items (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.values (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.OrderedDict - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.OrderedDict.itervalues (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__addViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.run (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.setChainManager (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.hasIntersectionWith (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.getViewByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__removeViewEventListeners (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.isViewInChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.removeViewByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._LoadingChain - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._LoadingChain._LoadingChain__loadNextView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.SingleViewContainer.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.SingleViewContainer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.SingleViewContainer._addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.SingleViewContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.SingleViewContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.SingleViewContainer._addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._ChainManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ChainManager.addChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ChainManager.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ChainManager.removeChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ChainManager.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ChainManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ChainManager.getChainByViewKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.DefaultContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ChainItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.PopUpContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.IContainerManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.IContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.IContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.IContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.IContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ExternalCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ExternalCriteria - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ExternalCriteria.find (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **INHERITS** -> gui.Scaleform.framework.ScopeControllers.ScopeController (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__removeCustomScope (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._GlobalScopeController__componentUnRegisteringHandler (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.GlobalScopeController - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.GlobalScopeController._handleViewDispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.findViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection._onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.removeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers._ViewCollection - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers._ViewCollection.addView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ViewLoadMode - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.managers.containers.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.CallableDelayer - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.CallableDelayer.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.Event - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.Event.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.framework.managers.containers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.VIEW_SEARCH_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_hideContainersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getViewS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_registerContainerS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_bringToFrontS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_closePopUpsS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_unregisterContainerS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isContainerShownS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_showContainersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_getVisibleLayersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_isOnTopS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManagerMeta.as_setVisibleLayersS (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.framework.managers.containers.ContainerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManager - **INHERITS** -> gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.containers.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.framework.managers.containers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.containers.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)