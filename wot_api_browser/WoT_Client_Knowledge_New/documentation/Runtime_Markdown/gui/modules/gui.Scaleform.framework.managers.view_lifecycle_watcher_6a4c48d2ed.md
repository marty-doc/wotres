# gui.Scaleform.framework.managers.view_lifecycle_watcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.managers.view_lifecycle_watcher
- **Objects:** 19
- **Updated:** 2026-12-02 11:03:29

## Objects

### gui.Scaleform.framework.managers.view_lifecycle_watcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IViewLifecycleHandler", 
    "ViewLifecycleWatcher", 
    "absolute_import", 
    "weakref"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "monitoredViewKeys", 
    "onViewAlreadyCreated", 
    "onViewAlreadyLoaded", 
    "onViewCreated", 
    "onViewDestroyed", 
    "onViewLoaded", 
    "onViewLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.monitoredViewKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ViewLifecycleWatcher__onViewCreated", 
    "_ViewLifecycleWatcher__onViewDisposed", 
    "_ViewLifecycleWatcher__onViewLoaded", 
    "_ViewLifecycleWatcher__onViewLoading", 
    "_ViewLifecycleWatcher__subscribeOnViewEvents", 
    "_ViewLifecycleWatcher__unsubscribeFromViewEvents", 
    "monitoredViewKeys", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.monitoredViewKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, containerManager, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

### gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher"
}

## Relationships

- gui.Scaleform.framework.managers.view_lifecycle_watcher - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_PROPERTY** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)