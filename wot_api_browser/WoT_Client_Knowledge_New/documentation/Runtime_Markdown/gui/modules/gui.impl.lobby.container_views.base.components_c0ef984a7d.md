# gui.impl.lobby.container_views.base.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.container_views.base.components
- **Objects:** 95
- **Updated:** 2026-12-02 11:11:13

## Objects

### gui.impl.lobby.container_views.base.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/container_views/base/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ComponentBase", 
    "ContainerBase", 
    "ContainerLifecycleEvents", 
    "Event", 
    "InteractionController", 
    "SoftException", 
    "ViewImpl", 
    "ref", 
    "typing"
  ]
}

### gui.impl.lobby.container_views.base.components.ComponentBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_ComponentBase__subscribeToLifecycleEvents", 
    "_ComponentBase__unsubscribeFromLifecycleEvents", 
    "_fillViewModel", 
    "_finalize", 
    "_getEvents", 
    "_getViewModel", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "events", 
    "key", 
    "parent", 
    "refreshView", 
    "setData", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__subscribeToLifecycleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.container_views.base.components.ComponentBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.refreshView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ComponentBase.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ComponentBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_ContainerBase__addComponents", 
    "_ContainerBase__callComponentMethod", 
    "_ContainerBase__createIterationController", 
    "_ContainerBase__removeComponents", 
    "_fillViewModel", 
    "_finalize", 
    "_getComponents", 
    "_getContext", 
    "_getInteractionControllerCls", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_subscribe", 
    "_swapShowingStates", 
    "_swapStates", 
    "_unsubscribe", 
    "components", 
    "context", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "interactionCtrl", 
    "lifecycleEvents", 
    "refresh"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__addComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__callComponentMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__createIterationController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__removeComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._getComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._getInteractionControllerCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.ContainerBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.components

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.interactionCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.lifecycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerBase.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerBase"
}

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents"
}

### gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents"
}

### gui.impl.lobby.container_views.base.components.Event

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

### gui.impl.lobby.container_views.base.components.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.Event"
}

### gui.impl.lobby.container_views.base.components.InteractionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "context", 
    "eventsProvider", 
    "itemsCache", 
    "refresh", 
    "subscribe", 
    "unsubscribe", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController._getEventsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.eventsProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.InteractionController.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.container_views.base.components.InteractionController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.container_views.base.components.SoftException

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

### gui.impl.lobby.container_views.base.components.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.components.ViewImpl"
}

### gui.impl.lobby.container_views.base.components.ref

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

## Relationships

- gui.impl.lobby.container_views.base.components.ContainerBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__callComponentMethod (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._getInteractionControllerCls (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__removeComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onReady (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onShown (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ContainerBase.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ContainerBase.interactionCtrl (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._getComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__addComponents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ContainerBase.lifecycleEvents (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._initialize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._ContainerBase__createIterationController (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ContainerBase.components (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerBase._getContext (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.InteractionController.eventsProvider (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.InteractionController.refresh (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.InteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.InteractionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.InteractionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.InteractionController.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.InteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.InteractionController - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.InteractionController.view (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ContainerLifecycleEvents.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ComponentBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__subscribeToLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onReady (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._swapShowingStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onHidden (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._getViewModel (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._subscribe (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onShown (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ComponentBase.events (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onLoaded (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.setData (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._swapStates (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._ComponentBase__unsubscribeFromLifecycleEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ComponentBase.parent (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onFocus (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ComponentBase.key (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase._initialize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ComponentBase.refreshView (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ComponentBase - **DECLARES_PROPERTY** -> gui.impl.lobby.container_views.base.components.ComponentBase.context (Runtime property descriptor)
- gui.impl.lobby.container_views.base.components - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.container_views.base.components.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.components.ref - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.components.Event - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.components.Event.clear (Runtime class dictionary)