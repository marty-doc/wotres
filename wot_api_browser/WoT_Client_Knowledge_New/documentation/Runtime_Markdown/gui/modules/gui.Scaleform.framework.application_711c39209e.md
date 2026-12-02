# gui.Scaleform.framework.application

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.framework.application
- **Objects:** 203
- **Updated:** 2026-12-02 11:03:22

## Objects

### gui.Scaleform.framework.application

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/framework/application.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "AppEntry", 
    "AppLifeCycleEvent", 
    "ApplicationMeta", 
    "DAAPIRootBridge", 
    "EVENT_BUS_SCOPE", 
    "FlashComponentWrapper", 
    "GUI_CTRL_MODE_FLAG", 
    "GameEvent", 
    "IGuiLoader", 
    "ISettingsCore", 
    "LoadViewEvent", 
    "MainView", 
    "MainWindow", 
    "ViewEventsListener", 
    "WindowStatus", 
    "_WULF_COMPONENT_CLASS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_guiResetters", 
    "g_repeatKeyHandlers", 
    "logging", 
    "settings_constants", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "_AppEntry__onAppResolutionChanged", 
    "_AppEntry__onMainWindowStatusChanged", 
    "_AppEntry__onScreenResolutionChanged", 
    "_addGameCallbacks", 
    "_createCacheManager", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createEventLogMgr", 
    "_createGameInputManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
    "_createManagers", 
    "_createPopoverManager", 
    "_createSoundManager", 
    "_createToolTipManager", 
    "_createTutorialManager", 
    "_createTweenManager", 
    "_createUILoggerManager", 
    "_createUtilsManager", 
    "_createVoiceChatManager", 
    "_getRequiredLibraries", 
    "_loadWaiting", 
    "_removeGameCallbacks", 
    "_setup", 
    "active", 
    "afterCreate", 
    "appNS", 
    "attachCursor", 
    "beforeDelete", 
    "blurBackgroundViews", 
    "cacheManager", 
    "colorManager", 
    "containerManager", 
    "contextMenuManager", 
    "ctrlModeFlags", 
    "cursorMgr", 
    "detachCursor", 
    "eventLogMgr", 
    "fireEventAfterInitialization", 
    "gameInputManager", 
    "getBackgroundAlpha", 
    "getToolTipMgr", 
    "graphicsOptimizationManager", 
    "guiLoader", 
    "imageManager", 
    "initialized", 
    "isModalViewShown", 
    "loadView", 
    "loaderManager", 
    "onAsInitializationCompleted", 
    "popoverManager", 
    "printObjectsReport", 
    "setBackgroundAlpha", 
    "setCacheMgr", 
    "setColorSchemeMgr", 
    "setContainerMgr", 
    "setContextMenuMgr", 
    "setCursorMgr", 
    "setEventLogMgr", 
    "setGameInputMgr", 
    "setGlobalVarsMgr", 
    "setGraphicsOptimizationManager", 
    "setImageManager", 
    "setLoaderMgr", 
    "setMouseEventsEnabled", 
    "setPopoverMgr", 
    "setSoundMgr", 
    "setTextMgr", 
    "setTooltipMgr", 
    "setTutorialMgr", 
    "setTweenMgr", 
    "setUILoggerMgr", 
    "setUtilsMgr", 
    "setVoiceChatMgr", 
    "settingsCore", 
    "soundManager", 
    "syncCursor", 
    "tutorialManager", 
    "unblurBackgroundViews", 
    "updateScale", 
    "updateStage", 
    "updateTooltip", 
    "utilsManager", 
    "varsManager", 
    "voiceChatManager", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper", 
    "gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._AppEntry__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._AppEntry__onMainWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._AppEntry__onScreenResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry._addGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry._createCacheManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.AppEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry._createGameInputManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.framework.application.AppEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.framework.application.AppEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.application.AppEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.framework.application.AppEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry._removeGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.appNS

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.blurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.cacheManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.colorManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.containerManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.contextMenuManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.AppEntry.ctrlModeFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.cursorMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.eventLogMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry.fireEventAfterInitialization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry.gameInputManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.framework.application.AppEntry.getBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.getToolTipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.graphicsOptimizationManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.framework.application.AppEntry.imageManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.initialized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.loaderManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.onAsInitializationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.popoverManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.printObjectsReport

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setCacheMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setColorSchemeMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setContainerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setContextMenuMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.AppEntry.setCursorMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppEntry.setGameInputMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.framework.application.AppEntry.setGlobalVarsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.framework.application.AppEntry.setImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setLoaderMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setMouseEventsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.framework.application.AppEntry.setPopoverMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setSoundMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setTextMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.AppEntry.setTooltipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setTutorialMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setTweenMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setUILoggerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.application.AppEntry.setUtilsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.setVoiceChatMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.framework.application.AppEntry.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.tutorialManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.unblurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

### gui.Scaleform.framework.application.AppEntry.updateScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, w, h, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.updateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipData, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.utilsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.varsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppEntry.voiceChatManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.framework.application.AppEntry.waitingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.AppLifeCycleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATING", 
    "DESTROYED", 
    "INITIALIZED", 
    "INITIALIZING", 
    "ns"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.AppLifeCycleEvent.ns

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.AppLifeCycleEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.ApplicationMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "as_blurBackgroundViewsS", 
    "as_disposeS", 
    "as_isDAAPIInitedS", 
    "as_loadLibrariesS", 
    "as_populateS", 
    "as_registerManagersS", 
    "as_setMouseEventsEnabledS", 
    "as_unblurBackgroundViewsS", 
    "as_updateStageS", 
    "handleGlobalKeyEvent", 
    "onAsInitializationCompleted", 
    "setCacheMgr", 
    "setColorSchemeMgr", 
    "setContainerMgr", 
    "setContextMenuMgr", 
    "setCursorMgr", 
    "setEventLogMgr", 
    "setGameInputMgr", 
    "setGlobalVarsMgr", 
    "setGraphicsOptimizationManager", 
    "setImageManager", 
    "setLoaderMgr", 
    "setPopoverMgr", 
    "setSoundMgr", 
    "setTextMgr", 
    "setTooltipMgr", 
    "setTutorialMgr", 
    "setTweenMgr", 
    "setUILoggerMgr", 
    "setUtilsMgr", 
    "setVoiceChatMgr"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_blurBackgroundViewsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_disposeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_isDAAPIInitedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_loadLibrariesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, list)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_populateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_registerManagersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.as_setMouseEventsEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.framework.application.ApplicationMeta.as_unblurBackgroundViewsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

### gui.Scaleform.framework.application.ApplicationMeta.as_updateStageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, w, h, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.handleGlobalKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.framework.application.ApplicationMeta.onAsInitializationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setCacheMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setColorSchemeMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setContainerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setContextMenuMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.ApplicationMeta.setCursorMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.ApplicationMeta.setGameInputMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.framework.application.ApplicationMeta.setGlobalVarsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.framework.application.ApplicationMeta.setImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setLoaderMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setPopoverMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setSoundMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setTextMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.framework.application.ApplicationMeta.setTooltipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setTutorialMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setTweenMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setUILoggerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.application.ApplicationMeta.setUtilsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.ApplicationMeta.setVoiceChatMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mgr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ApplicationMeta"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.framework.application.DAAPIRootBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DAAPIRootBridge__initCallback", 
    "_DAAPIRootBridge__isInited", 
    "_DAAPIRootBridge__pyScript", 
    "_DAAPIRootBridge__rootPath", 
    "_onSWFInited", 
    "clear", 
    "setPyScript"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.DAAPIRootBridge._onSWFInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.DAAPIRootBridge.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.DAAPIRootBridge.setPyScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyScript)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.DAAPIRootBridge"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.framework.application.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.FlashComponentWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_FlashComponentWrapper__doActivate", 
    "active", 
    "addExternalCallback", 
    "addExternalCallbacks", 
    "afterCreate", 
    "beforeDelete", 
    "close", 
    "component", 
    "createComponent", 
    "getMember", 
    "handleExternalInterfaceCallback", 
    "isActive", 
    "isVisible", 
    "movie", 
    "moviePath", 
    "movieUid", 
    "removeAllCallbacks", 
    "removeExternalCallback", 
    "removeExternalCallbacks", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.application.FlashComponentWrapper._FlashComponentWrapper__doActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command, function)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.component

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.createComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.getMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.handleExternalInterfaceCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.movie

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.moviePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.movieUid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeAllCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallback

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.FlashComponentWrapper.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.FlashComponentWrapper"
}

### gui.Scaleform.framework.application.GUI_CTRL_MODE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.framework.application.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.framework.application.IGuiLoader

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

### gui.Scaleform.framework.application.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.Scaleform.framework.application.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.Scaleform.framework.application.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.framework.application.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.framework.application.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.IGuiLoader"
}

### gui.Scaleform.framework.application.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

### gui.Scaleform.framework.application.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.framework.application.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.framework.application.MainView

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
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.framework.application.MainWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.Scaleform.framework.application.MainWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.MainWindow"
}

### gui.Scaleform.framework.application.MainWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.MainWindow"
}

### gui.Scaleform.framework.application.ViewEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_addListeners", 
    "_dispose", 
    "_handleEvent", 
    "_populate", 
    "_removeListeners", 
    "addWaitingEvent", 
    "handleEvent", 
    "handleWaitingEvents"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener._handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener.addWaitingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.ViewEventsListener.handleWaitingEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.framework.application.ViewEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.framework.application.WindowStatus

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

### gui.Scaleform.framework.application._WULF_COMPONENT_CLASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WulfFlashComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.framework.application._logger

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

## Relationships

- gui.Scaleform.framework.application.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.ViewEventsListener - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener.addWaitingEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener._dispose (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener._removeListeners (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener.handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener._populate (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener._addListeners (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener.handleWaitingEvents (Runtime class dictionary)
- gui.Scaleform.framework.application.ViewEventsListener - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ViewEventsListener._handleEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.framework.application.AppEntry - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.framework.application.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.framework.application - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.framework.application.FlashComponentWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.afterCreate (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.FlashComponentWrapper.moviePath (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.FlashComponentWrapper.component (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.createComponent (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.active (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.close (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.FlashComponentWrapper.movieUid (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.removeAllCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.handleExternalInterfaceCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.setVisible (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.FlashComponentWrapper.movie (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.addExternalCallback (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper._FlashComponentWrapper__doActivate (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.getMember (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.beforeDelete (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.FlashComponentWrapper.isActive (Runtime property descriptor)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.isVisible (Runtime class dictionary)
- gui.Scaleform.framework.application.FlashComponentWrapper - **DECLARES_METHOD** -> gui.Scaleform.framework.application.FlashComponentWrapper.removeExternalCallbacks (Runtime class dictionary)
- gui.Scaleform.framework.application.MainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.framework.application.DAAPIRootBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.framework.application.DAAPIRootBridge._onSWFInited (Runtime class dictionary)
- gui.Scaleform.framework.application.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.framework.application.DAAPIRootBridge.clear (Runtime class dictionary)
- gui.Scaleform.framework.application.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.framework.application.DAAPIRootBridge.setPyScript (Runtime class dictionary)
- gui.Scaleform.framework.application.MainWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.Scaleform.framework.application.MainWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.application.MainWindow._finalize (Runtime class dictionary)
- gui.Scaleform.framework.application.MainWindow - **DECLARES_METHOD** -> gui.Scaleform.framework.application.MainWindow._initialize (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.framework.application.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.framework.application - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.framework.application.GUI_CTRL_MODE_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.framework.application.AppLifeCycleEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.AppLifeCycleEvent - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.AppLifeCycleEvent.ns (Runtime property descriptor)
- gui.Scaleform.framework.application.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.framework.application - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.framework.application.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework.application.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.framework.application.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.application.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.framework.application.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.framework.application.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.framework.application.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.framework.application.ApplicationMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setTextMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_registerManagersS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_unblurBackgroundViewsS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_setMouseEventsEnabledS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_loadLibrariesS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_isDAAPIInitedS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_blurBackgroundViewsS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setImageManager (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.as_updateStageS (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.framework.application.ApplicationMeta - **DECLARES_METHOD** -> gui.Scaleform.framework.application.ApplicationMeta.setEventLogMgr (Runtime class dictionary)