# gui.impl.common.fade_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.fade_manager
- **Objects:** 237
- **Updated:** 2026-12-02 11:06:11

## Objects

### gui.impl.common.fade_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/fade_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AsyncEvent", 
    "AsyncEventWithTimout", 
    "AsyncSemaphore", 
    "BRING_TO_FRONT_FRAMES_COUNT", 
    "BattleReplay", 
    "BigWorld", 
    "BrokenPromiseError", 
    "DefaultFadingCover", 
    "FADE_IN_DURATION", 
    "FADE_OUT_DURATION", 
    "FadeManager", 
    "FadingCoverViewModel", 
    "FadingCoverWindow", 
    "IAppLoader", 
    "ICover", 
    "IFadingController", 
    "IGuiLoader", 
    "PyResAccessor", 
    "R", 
    "UseFading", 
    "View", 
    "ViewSettings", 
    "WAIT_FOR_EVENT_TIMEOUT", 
    "Window", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowSettings", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "dependency", 
    "dispatcherFadeWrapper", 
    "events", 
    "forwardAsFuture", 
    "g_eventBus", 
    "logging", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.AsyncEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent.is_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEvent.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEventWithTimout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "set", 
    "update", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncEvent"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEventWithTimout.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEventWithTimout.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncEventWithTimout.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncEventWithTimout"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.AsyncSemaphore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_cancel", 
    "acquire", 
    "destroy", 
    "release"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.common.fade_manager.AsyncSemaphore._cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promise)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.common.fade_manager.AsyncSemaphore.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.common.fade_manager.AsyncSemaphore.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.AsyncSemaphore.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.AsyncSemaphore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.common.fade_manager.BRING_TO_FRONT_FRAMES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.BrokenPromiseError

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fadingCompleteHandler", 
    "_finalize", 
    "_onComplete", 
    "_onLoading", 
    "fadeIn", 
    "fadeOut", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "gui.impl.common.fade_manager.ICover"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover._fadingCompleteHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.DefaultFadingCover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.DefaultFadingCover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.DefaultFadingCover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FADE_IN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FADE_OUT_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_appLoader", 
    "_bringToFront", 
    "_coverFactory", 
    "_currentWindow", 
    "_doHide", 
    "_doShow", 
    "_gui", 
    "_isDestroyed", 
    "_layer", 
    "_semaphore", 
    "_transit", 
    "_windowStatusChanged", 
    "destroy", 
    "hide", 
    "hideImmediately", 
    "isAnimating", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager._bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, framesLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager._doHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager._doShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager._transit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager._windowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.common.fade_manager.FadeManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager.hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager.isAnimating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadeManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getFadeInDuration", 
    "getFadeOutDuration", 
    "getIsVisible", 
    "onFadingInComplete", 
    "onFadingOutComplete", 
    "setBackground", 
    "setFadeInDuration", 
    "setFadeOutDuration", 
    "setIsVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.getFadeInDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.getFadeOutDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.setFadeInDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.setFadeOutDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverViewModel.setIsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cover", 
    "_preloaded", 
    "fadeIn", 
    "fadeOut", 
    "preload"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverWindow._cover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverWindow.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverWindow.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.FadingCoverWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.FadingCoverWindow"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.common.fade_manager.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.ICover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fadeIn", 
    "fadeOut"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.ICover.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.ICover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.ICover.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.ICover"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.IFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.fade_manager.IFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.fade_manager.IFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.common.fade_manager.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.common.fade_manager.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.common.fade_manager.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.common.fade_manager.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.impl.common.fade_manager.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.common.fade_manager.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, XML and Game Configuration

### gui.impl.common.fade_manager.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.common.fade_manager.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### gui.impl.common.fade_manager.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.fade_manager.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.PyResAccessor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.common.fade_manager.UseFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__args", 
    "_View__eventManager", 
    "_View__isFocused", 
    "_View__isShown", 
    "_View__kwargs", 
    "_View__showingStatus", 
    "_View__soundExtension", 
    "_View__viewModel", 
    "_View__viewStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cOnViewEventReceived", 
    "_cReady", 
    "_cShowingStatusChanged", 
    "_cViewStatusChanged", 
    "_finalize", 
    "_initialize", 
    "_onFocus", 
    "_onHidden", 
    "_onLoaded", 
    "_onLoading", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "_swapStates", 
    "addChild", 
    "canBeClosed", 
    "checkViewFlags", 
    "createContextMenu", 
    "createPopOver", 
    "createToolTip", 
    "destroy", 
    "destroyWindow", 
    "getChild", 
    "getChildView", 
    "getParentView", 
    "getParentWindow", 
    "getViewModel", 
    "getWindow", 
    "hide", 
    "isFocused", 
    "layer", 
    "layoutID", 
    "load", 
    "onFocusChanged", 
    "onShowingStatusChanged", 
    "onStatusChanged", 
    "removeChild", 
    "setChildView", 
    "sharedLayoutID", 
    "show", 
    "showingStatus", 
    "soundManager", 
    "uniqueID", 
    "viewFlags", 
    "viewStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cOnViewEventReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.View._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._cViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View._swapStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.checkViewFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.fade_manager.View.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.View.destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, childId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.getChildView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.getParentView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.fade_manager.View.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

### gui.impl.common.fade_manager.View.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.removeChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.setChildView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.impl.common.fade_manager.View.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.viewFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.View.viewStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.View"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WAIT_FOR_EVENT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### gui.impl.common.fade_manager.Window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_Window__attachToContent", 
    "_Window__attachToDecorator", 
    "_Window__detachFromContent", 
    "_Window__detachFromDecorator", 
    "_Window__em", 
    "_Window__isFocused", 
    "_Window__isReady", 
    "_Window__isShown", 
    "_Window__onContentStatusChanged", 
    "_Window__onDecoratorStatusChanged", 
    "_Window__showingStatus", 
    "_Window__windowStatus", 
    "_cFini", 
    "_cFocusChanged", 
    "_cInit", 
    "_cPositionChanged", 
    "_cReady", 
    "_cResized", 
    "_cShowingStatusChanged", 
    "_cWindowStatusChanged", 
    "_finalize", 
    "_getDecoratorViewModel", 
    "_initialize", 
    "_onContentReady", 
    "_onContentReleased", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onFocus", 
    "_onHidden", 
    "_onReady", 
    "_onShown", 
    "_swapShowingStates", 
    "canBeClosed", 
    "checkWindowFlags", 
    "content", 
    "decorator", 
    "destroy", 
    "getName", 
    "globalPosition", 
    "hide", 
    "isFocused", 
    "isHidden", 
    "isModal", 
    "isReady", 
    "layer", 
    "load", 
    "modalityFlag", 
    "onFocusChanged", 
    "onPositionChanged", 
    "onReady", 
    "onShowingStatusChanged", 
    "onSizeChanged", 
    "onStatusChanged", 
    "parent", 
    "position", 
    "reload", 
    "resetLayer", 
    "setContent", 
    "setDecorator", 
    "setLayer", 
    "setParent", 
    "show", 
    "showingStatus", 
    "size", 
    "stateFlag", 
    "tryFocus", 
    "typeFlag", 
    "uniqueID", 
    "windowFlags", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._Window__attachToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._Window__attachToDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window._Window__detachFromContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._Window__detachFromDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window._Window__onContentStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._Window__onDecoratorStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window._cFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cFocusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cShowingStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._cWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.common.fade_manager.Window._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._getDecoratorViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

### gui.impl.common.fade_manager.Window._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onContentReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._onShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window._swapShowingStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldStatus, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.checkWindowFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.impl.common.fade_manager.Window.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.globalPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.hide

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.modalityFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.resetLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.setDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, decorator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### gui.impl.common.fade_manager.Window.setLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.stateFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.tryFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.typeFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.uniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.windowFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.Window.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.Window"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.common.fade_manager.WindowFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.WindowLayer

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.WindowSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_WindowSettings__proxy", 
    "areaID", 
    "clear", 
    "content", 
    "decorator", 
    "flags", 
    "layer", 
    "name", 
    "ownerViewID", 
    "parent", 
    "proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.decorator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model, Resources and Configuration

### gui.impl.common.fade_manager.WindowSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.ownerViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

### gui.impl.common.fade_manager.WindowSettings.parent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.fade_manager.WindowSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.common.fade_manager.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.common.fade_manager._logger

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

### gui.impl.common.fade_manager.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.common.fade_manager.dispatcherFadeWrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, fadeCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.common.fade_manager.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.fade_manager.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.common.fade_manager.UseFading - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.FadeManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager._doHide (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager.show (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager.hideImmediately (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager._bringToFront (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager._doShow (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager._transit (Runtime class dictionary)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.FadeManager.isAnimating (Runtime property descriptor)
- gui.impl.common.fade_manager.FadeManager - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadeManager.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.impl.common.fade_manager.AsyncSemaphore - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncSemaphore - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncSemaphore._cancel (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncSemaphore.release (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncSemaphore.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncSemaphore - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncSemaphore.acquire (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **INHERITS** -> wg_async.AsyncObject (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent.set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent._cancel (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent.is_set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEvent - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEvent.wait (Runtime class dictionary)
- gui.impl.common.fade_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.fade_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.common.fade_manager.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.load (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cFocusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cInit (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.uniqueID (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.show (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.tryFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.typeFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cFini (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._swapShowingStates (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.showingStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cPositionChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.setParent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.resetLayer (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onContentReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.windowFlags (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.content (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__detachFromContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.isReady (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onShown (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.size (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.isHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onContentReleased (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cResized (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onDecoratorReady (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.parent (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._Window__attachToContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._onDecoratorReleased (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.canBeClosed (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.checkWindowFlags (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.decorator (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.setContent (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.globalPosition (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.setDecorator (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.isModal (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.setLayer (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.reload (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.isFocused (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.stateFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.modalityFlag (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.position (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window.getName (Runtime class dictionary)
- gui.impl.common.fade_manager.Window - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.Window.windowStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.Window - **DECLARES_METHOD** -> gui.impl.common.fade_manager.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncEventWithTimout - **INHERITS** -> wg_async.AsyncEvent (Runtime class __bases__)
- gui.impl.common.fade_manager.AsyncEventWithTimout - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEventWithTimout.set (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEventWithTimout - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEventWithTimout.update (Runtime class dictionary)
- gui.impl.common.fade_manager.AsyncEventWithTimout - **DECLARES_METHOD** -> gui.impl.common.fade_manager.AsyncEventWithTimout.wait (Runtime class dictionary)
- gui.impl.common.fade_manager.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IGuiLoader.init (Runtime class dictionary)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.common.fade_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.common.fade_manager.FadingCoverViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.getBackground (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.setFadeOutDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.setBackground (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.setFadeInDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.getFadeOutDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.setIsVisible (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.getFadeInDuration (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverViewModel - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverViewModel.getIsVisible (Runtime class dictionary)
- gui.impl.common.fade_manager.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.View - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.impl.common.fade_manager.View - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.layoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.uniqueID (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getParentWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cViewStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.createPopOver (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.addChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cInit (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getChildView (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._swapShowingStates (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cFini (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.viewFlags (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.showingStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.createToolTip (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.show (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cReady (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onHidden (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.load (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onReady (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.soundManager (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onShown (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.destroy (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onLoaded (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._swapStates (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onFocus (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.isFocused (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.View.viewStatus (Runtime property descriptor)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getParentView (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.createContextMenu (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.canBeClosed (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.destroyWindow (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.setChildView (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.getViewModel (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._onLoading (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._initialize (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cFocusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.removeChild (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cOnViewEventReceived (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View._cShowingStatusChanged (Runtime class dictionary)
- gui.impl.common.fade_manager.View - **DECLARES_METHOD** -> gui.impl.common.fade_manager.View.checkViewFlags (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.common.fade_manager.FadingCoverWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.common.fade_manager.FadingCoverWindow - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverWindow.preload (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverWindow - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.FadingCoverWindow._cover (Runtime property descriptor)
- gui.impl.common.fade_manager.FadingCoverWindow - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverWindow.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager.FadingCoverWindow - **DECLARES_METHOD** -> gui.impl.common.fade_manager.FadingCoverWindow.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.common.fade_manager.WindowSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.layer (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.name (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.parent (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_METHOD** -> gui.impl.common.fade_manager.WindowSettings.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.ownerViewID (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.content (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.flags (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.proxy (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.decorator (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.WindowSettings.areaID (Runtime property descriptor)
- gui.impl.common.fade_manager.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.fade_manager.IFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.fade_manager.IFadingController - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IFadingController.hide (Runtime class dictionary)
- gui.impl.common.fade_manager.IFadingController - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IFadingController.show (Runtime class dictionary)
- gui.impl.common.fade_manager.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.common.fade_manager.ICover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.ICover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.ICover.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager.ICover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.ICover.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.common.fade_manager - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.common.fade_manager.DefaultFadingCover - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.fade_manager.DefaultFadingCover - **INHERITS** -> gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.impl.common.fade_manager.DefaultFadingCover - **DECLARES_METHOD** -> gui.impl.common.fade_manager.DefaultFadingCover.fadeIn (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> time (Runtime module namespace reference)
- gui.impl.common.fade_manager.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_METHOD** -> gui.impl.common.fade_manager.ViewSettings.clear (Runtime class dictionary)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.ViewSettings.flags (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.common.fade_manager.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.fade_manager.ViewSettings.model (Runtime property descriptor)
- gui.impl.common.fade_manager.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.fini (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.init (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.common.fade_manager.IAppLoader - **DECLARES_METHOD** -> gui.impl.common.fade_manager.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.common.fade_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.common.fade_manager.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.num (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.values (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.items (Runtime class dictionary)
- gui.impl.common.fade_manager.PyResAccessor - **DECLARES_METHOD** -> gui.impl.common.fade_manager.PyResAccessor.length (Runtime class dictionary)