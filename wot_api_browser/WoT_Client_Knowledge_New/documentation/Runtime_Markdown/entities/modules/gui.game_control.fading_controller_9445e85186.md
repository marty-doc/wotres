# gui.game_control.fading_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.fading_controller
- **Objects:** 33
- **Updated:** 2026-12-02 11:05:19

## Objects

### gui.game_control.fading_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/fading_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DefaultFadingCover", 
    "FadeManager", 
    "FadingController", 
    "IFadingController", 
    "absolute_import", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover._fadingCompleteHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.fading_controller.DefaultFadingCover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.DefaultFadingCover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.fading_controller.DefaultFadingCover"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.fading_controller.FadeManager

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager._bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, framesLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager._doHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager._doShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager._transit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager._windowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.game_control.fading_controller.FadeManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager.hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager.isAnimating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadeManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadeManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFadeManager", 
    "_hideImmediately", 
    "hide", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFadingController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController._getFadeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController._hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.FadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.FadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.IFadingController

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.IFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.IFadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.IFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.fading_controller.IFadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.fading_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.fading_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.fading_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_control.fading_controller.IFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.fading_controller.IFadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.IFadingController.hide (Runtime class dictionary)
- gui.game_control.fading_controller.IFadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.IFadingController.show (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager._doHide (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager.show (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager._windowStatusChanged (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager.hideImmediately (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager._bringToFront (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager._doShow (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager.hide (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager._transit (Runtime class dictionary)
- gui.game_control.fading_controller.FadeManager - **DECLARES_PROPERTY** -> gui.game_control.fading_controller.FadeManager.isAnimating (Runtime property descriptor)
- gui.game_control.fading_controller.FadeManager - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadeManager.destroy (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **INHERITS** -> skeletons.gui.game_control.IFadingController (Runtime class __bases__)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController.hide (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController.show (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController._getFadeManager (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController.onDisconnected (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.fading_controller.FadingController - **DECLARES_METHOD** -> gui.game_control.fading_controller.FadingController._hideImmediately (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.game_control.fading_controller.DefaultFadingCover - **INHERITS** -> gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> gui.game_control.fading_controller.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> gui.game_control.fading_controller.DefaultFadingCover._finalize (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> gui.game_control.fading_controller.DefaultFadingCover._onLoading (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> gui.game_control.fading_controller.DefaultFadingCover.fadeOut (Runtime class dictionary)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_PROPERTY** -> gui.game_control.fading_controller.DefaultFadingCover.viewModel (Runtime property descriptor)
- gui.game_control.fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> gui.game_control.fading_controller.DefaultFadingCover.fadeIn (Runtime class dictionary)