# story_mode.gui.game_control.story_mode_fading_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.game_control.story_mode_fading_controller
- **Objects:** 37
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.game_control.story_mode_fading_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/game_control/story_mode_fading_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DefaultFadingCover", 
    "FadeManager", 
    "IS_STORY_MODE_FADE_IN_OUT_ON", 
    "IStoryModeFadingController", 
    "STORY_MODE_FADE_IN_DURATION", 
    "STORY_MODE_FADE_OUT_DURATION", 
    "StoryModeFadingController", 
    "StoryModeFadingCover", 
    "absolute_import", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._fadingCompleteHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._bringToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, framesLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._transit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager._windowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Platform and System Integration

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.isAnimating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.FadeManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.FadeManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.IS_STORY_MODE_FADE_IN_OUT_ON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.STORY_MODE_FADE_IN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.STORY_MODE_FADE_OUT_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController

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
    "story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._getFadeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingCover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.DefaultFadingCover"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### story_mode.gui.game_control.story_mode_fading_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.game_control.story_mode_fading_controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doHide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager._windowStatusChanged (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hideImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager._bringToFront (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager._doShow (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager._transit (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager.isAnimating (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_fading_controller.FadeManager - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.FadeManager.destroy (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **INHERITS** -> story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.hide (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.show (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._getFadeManager (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onDisconnected (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingController._hideImmediately (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.StoryModeFadingCover - **INHERITS** -> gui.impl.common.fade_manager.DefaultFadingCover (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **INHERITS** -> gui.impl.common.fade_manager.ICover (Runtime class __bases__)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._fadingCompleteHandler (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._finalize (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover._onLoading (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeOut (Runtime class dictionary)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_PROPERTY** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.viewModel (Runtime property descriptor)
- story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover - **DECLARES_METHOD** -> story_mode.gui.game_control.story_mode_fading_controller.DefaultFadingCover.fadeIn (Runtime class dictionary)