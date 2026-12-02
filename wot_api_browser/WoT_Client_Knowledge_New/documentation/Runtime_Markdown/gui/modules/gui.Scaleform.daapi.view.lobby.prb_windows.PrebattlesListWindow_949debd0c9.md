# gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow
- **Objects:** 16
- **Updated:** 2026-12-02 11:01:42

## Objects

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattlesListWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractWindowView", 
    "IGlobalListener", 
    "MESSENGER_VIEW_ALIAS", 
    "PrebattlesListWindow", 
    "absolute_import", 
    "events_dispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "chat", 
    "onWindowClose", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onUnregisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.chat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow - **IMPORTS** -> messenger.gui.events_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.PrebattlesListWindow._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattlesListWindow.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)