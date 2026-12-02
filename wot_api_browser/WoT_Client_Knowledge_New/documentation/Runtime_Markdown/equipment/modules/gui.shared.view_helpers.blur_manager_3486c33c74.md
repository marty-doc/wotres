# gui.shared.view_helpers.blur_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.view_helpers.blur_manager
- **Objects:** 106
- **Updated:** 2026-12-02 11:17:35

## Objects

### gui.shared.view_helpers.blur_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/view_helpers/blur_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "Blur", 
    "BlurEffect", 
    "BlurManager", 
    "CachedBlur", 
    "GUI", 
    "IAppLoader", 
    "IBlurController", 
    "IBlurEffect", 
    "ImmediateSceneBlur", 
    "ImmediateSceneBlurConfig", 
    "Int32IDGenerator", 
    "SceneBlur", 
    "SceneBlurConfig", 
    "UILayerBlur", 
    "UILayerBlurConfig", 
    "_DEFAULT_BLUR_ANIM_REPEAT_COUNT", 
    "_DEFAULT_UI_BLUR_RADIUS", 
    "_SPACE", 
    "_idsGenerator", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "findFirst", 
    "isnan", 
    "listvalues", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Blur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "register", 
    "unregister"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Blur.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Blur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.Blur.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prevBlur, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Blur.unregister

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Blur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "blurId", 
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBlurEffect"
  ]
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.BlurEffect.blurId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.BlurEffect.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects, Resources and Configuration

### gui.shared.view_helpers.blur_manager.BlurEffect.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.BlurEffect.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.BlurEffect.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurEffect"
}

**Additional Topics:** User Interface, Visual Effects, Resources and Configuration

### gui.shared.view_helpers.blur_manager.BlurManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_activeBlur", 
    "_findBlurToRestore", 
    "_isBlurInCache", 
    "_validateCache", 
    "clear", 
    "fini", 
    "registerBlur", 
    "unregisterBlur", 
    "updateBlur"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager._activeBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager._validateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.view_helpers.blur_manager.BlurManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager.registerBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.BlurManager.updateBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.BlurManager"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.CachedBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.IAppLoader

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

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills, Damage and Destruction

### gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Damage and Destruction

### gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Battle Logic, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Crew and Skills

### gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Crew and Skills, Entities and Components

### gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IAppLoader"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills

### gui.shared.view_helpers.blur_manager.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.blur_manager.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurController"
}

**Additional Topics:** User Interface, Entities and Components, Resources and Configuration, XML and Game Configuration

### gui.shared.view_helpers.blur_manager.IBlurEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.IBlurEffect.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

**Additional Topics:** User Interface, Visual Effects, Resources and Configuration

### gui.shared.view_helpers.blur_manager.IBlurEffect.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.IBlurEffect.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.IBlurEffect.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

**Additional Topics:** User Interface, Visual Effects

### gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.IBlurEffect"
}

**Additional Topics:** User Interface, Visual Effects, Resources and Configuration

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlur"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.Int32IDGenerator"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_clearRects", 
    "_globalBlur", 
    "_rects", 
    "apply", 
    "disable", 
    "getSpecificConfig", 
    "unregister"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlur._clearRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlur.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.SceneBlur.unregister

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.SceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.SceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.SceneBlurConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.UILayerBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "apply", 
    "disable", 
    "getSpecificConfig"
  ], 
  "bases": [
    "gui.shared.view_helpers.blur_manager.Blur"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.UILayerBlur.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.UILayerBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, blur)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlur"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.UILayerBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager.UILayerBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.UILayerBlurConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.view_helpers.blur_manager._DEFAULT_BLUR_ANIM_REPEAT_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager._DEFAULT_UI_BLUR_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager._SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager._idsGenerator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_Int32IDGenerator__currID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_Int32IDGenerator__nextID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.Int32IDGenerator"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.view_helpers.blur_manager.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.view_helpers.blur_manager.deque"
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.isnan

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

isnan(x) -> bool

Check if float x is not a number (NaN).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.view_helpers.blur_manager.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.view_helpers.blur_manager.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.extend (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.appendleft (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.popleft (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.pop (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.remove (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.append (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.reverse (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.count (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.rotate (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.clear (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.deque - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.deque.extendleft (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.Int32IDGenerator - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Int32IDGenerator.next (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlurConfig - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.UILayerBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager.UILayerBlur - **INHERITS** -> gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.UILayerBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.UILayerBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.UILayerBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.UILayerBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.UILayerBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlurConfig - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.Blur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Blur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Blur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Blur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Blur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.Blur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.Blur.register (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur - **INHERITS** -> gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.SceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlur.unregister (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlur._clearRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.SceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.SceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.addRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.removeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.CachedBlur.enabled (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.CachedBlur.changeRect (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.CachedBlur - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.CachedBlur.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur - **INHERITS** -> gui.shared.view_helpers.blur_manager.Blur (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.getSpecificConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.ImmediateSceneBlur - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.ImmediateSceneBlur.apply (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager._SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.BlurEffect - **INHERITS** -> skeletons.gui.game_control.IBlurEffect (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.BlurEffect.blurId (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurEffect - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.BlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurController - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurController.createBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurController - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.Int32IDGenerator (Instance found in module global namespace)
- gui.shared.view_helpers.blur_manager - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.view_helpers.blur_manager.BlurManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager.unregisterBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager._findBlurToRestore (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager.registerBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager.clear (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager._activeBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager._isBlurInCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager._validateCache (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.BlurManager - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.BlurManager.updateBlur (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurEffect.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurEffect.disable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurEffect.enable (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **DECLARES_PROPERTY** -> gui.shared.view_helpers.blur_manager.IBlurEffect.config (Runtime property descriptor)
- gui.shared.view_helpers.blur_manager.IBlurEffect - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IBlurEffect.updateConfig (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.fini (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.init (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.view_helpers.blur_manager.IAppLoader - **DECLARES_METHOD** -> gui.shared.view_helpers.blur_manager.IAppLoader.destroyBattle (Runtime class dictionary)