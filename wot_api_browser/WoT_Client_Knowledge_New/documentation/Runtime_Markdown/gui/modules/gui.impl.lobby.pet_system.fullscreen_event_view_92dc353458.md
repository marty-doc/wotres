# gui.impl.lobby.pet_system.fullscreen_event_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.fullscreen_event_view
- **Objects:** 39
- **Updated:** 2026-12-02 11:12:59

## Objects

### gui.impl.lobby.pet_system.fullscreen_event_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/fullscreen_event_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FullscreenEventView", 
    "FullscreenEventViewModel", 
    "FullscreenEventViewWindow", 
    "PetEvent", 
    "R", 
    "WindowFlags", 
    "WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_updateData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.event_view.PetEvent"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getEventId", 
    "getRewards", 
    "getRewardsType", 
    "onClose", 
    "setEventId", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetEvent__getRewards", 
    "_PetEvent__lobbyContext", 
    "_PetEvent__petController", 
    "_PetEvent__pushCreditsNotification", 
    "_PetEvent__pushGoodieNotification", 
    "_PetEvent__pushItemNotification", 
    "_PetEvent__systemMessages", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_pushRewardNotification", 
    "_updateData", 
    "_updateRewards", 
    "createToolTip", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushCreditsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushGoodieNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushItemNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._pushRewardNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.R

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

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl"
}

## Relationships

- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushGoodieNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushItemNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._PetEvent__pushCreditsNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.PetEvent._pushRewardNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView - **INHERITS** -> gui.impl.lobby.pet_system.event_view.PetEvent (Runtime class __bases__)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventView._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.fullscreen_event_view.FullscreenEventViewWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)