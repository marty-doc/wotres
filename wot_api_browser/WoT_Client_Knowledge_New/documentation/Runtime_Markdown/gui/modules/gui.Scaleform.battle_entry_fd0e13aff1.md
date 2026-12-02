# gui.Scaleform.battle_entry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.battle_entry
- **Objects:** 339
- **Updated:** 2026-12-02 11:00:41

## Objects

### gui.Scaleform.battle_entry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/battle_entry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ADDITIONAL_BATTLE_REQUIRED_LIBRARIES", 
    "AppEntry", 
    "BATTLE_REQUIRED_LIBRARIES", 
    "BattleColorSchemeManager", 
    "BattleEntry", 
    "BattleGameInputMgr", 
    "BattleVoiceChatManager", 
    "BigWorld", 
    "ContainerManager", 
    "ContextMenuManager", 
    "CursorManager", 
    "DAAPIRootBridge", 
    "DEPTH_OF_Battle", 
    "DefaultContainer", 
    "EVENT_BUS_SCOPE", 
    "GlobalVarsManager", 
    "GraphicsOptimizationManager", 
    "GuiGlobalSpaceID", 
    "ImageManager", 
    "InputKeyMode", 
    "LoaderManager", 
    "PopUpContainer", 
    "PopoverManager", 
    "R", 
    "SCALEFORM_SWF_PATH_V3", 
    "ScaleformTutorialManager", 
    "SoundManager", 
    "ToolTip", 
    "TopWindowContainer", 
    "TweenManager", 
    "UILoggerManager", 
    "UtilsManager", 
    "WindowLayer", 
    "absolute_import", 
    "collectBattleEntry", 
    "collectBattleTooltipsBuilders", 
    "uniprof", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onMainWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._AppEntry__onScreenResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry._addGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry._createCacheManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.AppEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry._createGameInputManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.AppEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.AppEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.battle_entry.AppEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.AppEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry._removeGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.appNS

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.blurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.cacheManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.colorManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.containerManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.contextMenuManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.AppEntry.ctrlModeFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.cursorMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.eventLogMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry.fireEventAfterInitialization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry.gameInputManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.AppEntry.getBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.getToolTipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.graphicsOptimizationManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.AppEntry.imageManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.initialized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.loaderManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.onAsInitializationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.popoverManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.printObjectsReport

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setCacheMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setColorSchemeMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setContainerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setContextMenuMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.AppEntry.setCursorMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.AppEntry.setGameInputMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.AppEntry.setGlobalVarsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.AppEntry.setImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setLoaderMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setMouseEventsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.battle_entry.AppEntry.setPopoverMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setSoundMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setTextMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.AppEntry.setTooltipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setTutorialMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setTweenMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setUILoggerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.battle_entry.AppEntry.setUtilsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.setVoiceChatMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.AppEntry.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.tutorialManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.unblurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

### gui.Scaleform.battle_entry.AppEntry.updateScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, w, h, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.updateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipData, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.utilsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.varsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.AppEntry.voiceChatManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.AppEntry.waitingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.AppEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleColorSchemeManager__onTeamChanged", 
    "_BattleColorSchemeManager__set3DFlagsColors", 
    "_BattleColorSchemeManager__set3DFlagsEmblem", 
    "_dispose", 
    "_populate", 
    "invalidateArenaInfo", 
    "sessionProvider", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleColorSchemeManager.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation

### gui.Scaleform.battle_entry.BattleColorSchemeManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleColorSchemeManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleEntry__getCursorFromContainer", 
    "_createColorSchemeManager", 
    "_createContainerManager", 
    "_createContextMenuManager", 
    "_createCursorManager", 
    "_createGlobalVarsManager", 
    "_createGraphicsOptimizationManager", 
    "_createImageManager", 
    "_createLoaderManager", 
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
    "_setup", 
    "afterCreate", 
    "beforeDelete", 
    "enterGuiControlMode", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._BattleEntry__getCursorFromContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.BattleEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.BattleEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.battle_entry.BattleEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.BattleEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.enterGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.hasGuiControlModeConsumers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *consumersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.leaveGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.battle_entry.BattleEntry.registerGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.BattleEntry.unregisterGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleEntry"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.BattleGameInputMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleGameInputMgr__consumers", 
    "_BattleGameInputMgr__ctrlModeName", 
    "_BattleGameInputMgr__keyHandlers", 
    "commendationsCtrl", 
    "enterGuiControlMode", 
    "guiSessionProvider", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "start", 
    "stop", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.enterGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.hasGuiControlModeConsumers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *consumersIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.leaveGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.registerGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.BattleGameInputMgr.unregisterGuiKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleGameInputMgr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.battle_entry.BattleVoiceChatManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onViewAdded", 
    "_showChatInitErrorMessage", 
    "_showChatInitSuccessMessage"
  ], 
  "bases": [
    "gui.Scaleform.managers.voice_chat.BaseVoiceChatManager"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.BattleVoiceChatManager._onViewAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

### gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitErrorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitSuccessMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.BattleVoiceChatManager"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.battle_entry.ContainerManager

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addLoadingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addViewToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoadInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView, loadParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._ContainerManager__showAndInitializeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.closePopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.destroyViews

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.getView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getViewByKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.getVisibleLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.hideContainers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.isContainerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.isModalViewsIsExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.isViewInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.loadChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.registerViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContainerManager.setVisibleLayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.showContainers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ContainerManager.unregisterViewContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContainerManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ContextMenuManager__disposeHandler", 
    "_ContextMenuManager__isMenuActive", 
    "_ContextMenuManager__onKeyDown", 
    "_dispose", 
    "_onOptionsChanged", 
    "_sendOptionsToFlash", 
    "getCurrentHandler", 
    "onHide", 
    "onOptionSelect", 
    "pyHide", 
    "requestOptions", 
    "show"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__disposeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__isMenuActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__onKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._onOptionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager._sendOptionsToFlash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

### gui.Scaleform.battle_entry.ContextMenuManager.getCurrentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager.pyHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager.requestOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlerType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.ContextMenuManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ContextMenuManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.CursorManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARROW", 
    "AUTO", 
    "BUTTON", 
    "DRAG_CLOSE", 
    "DRAG_OPEN", 
    "HAND", 
    "IBEAM", 
    "MOVE", 
    "RESIZE", 
    "ROTATE", 
    "_CursorManager__DAAPI_ERROR", 
    "_CursorManager__restoreDeviceMousePosition", 
    "_CursorManager__saveDeviceMousePosition", 
    "_CursorManager__setSFMousePosition", 
    "_populate", 
    "attachCursor", 
    "detachCursor", 
    "hide", 
    "resetMousePosition", 
    "setCursorForced", 
    "show", 
    "syncCursor"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager._CursorManager__restoreDeviceMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Controls and Input, Store and Purchases

### gui.Scaleform.battle_entry.CursorManager._CursorManager__saveDeviceMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mouseLeft, mouseTop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Controls and Input

### gui.Scaleform.battle_entry.CursorManager._CursorManager__setSFMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.CursorManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.resetMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.CursorManager.setCursorForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cursor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.CursorManager.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.CursorManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.Scaleform.battle_entry.DAAPIRootBridge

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DAAPIRootBridge._onSWFInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DAAPIRootBridge.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DAAPIRootBridge.setPyScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyScript)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.DAAPIRootBridge"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DEPTH_OF_Battle

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DefaultContainer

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.DefaultContainer._onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.DefaultContainer"
}

### gui.Scaleform.battle_entry.DefaultContainer._setMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.DefaultContainer"
}

### gui.Scaleform.battle_entry.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.GlobalVarsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_GlobalVarsManager__tutorialLoader", 
    "_isLoginLoadInfoRequested", 
    "getLocaleOverride", 
    "isAsia", 
    "isChina", 
    "isDevelopment", 
    "isFreeXpToTankman", 
    "isInRoaming", 
    "isKorea", 
    "isLoginLoadedAtFirstTime", 
    "isPersonalMissionsEnabled", 
    "isRentalsEnabled", 
    "isRoamingEnabled", 
    "isShowLangaugeBar", 
    "isShowLoginRssFeed", 
    "isShowServerStats", 
    "isTradeInEnabled", 
    "isTutorialRunning", 
    "isVehicleRestoreEnabled", 
    "isWalletAvailable", 
    "itemsCache", 
    "lobbyContext", 
    "tradeIn", 
    "wallet"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.getLocaleOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.GlobalVarsManager.isAsia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isChina

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isDevelopment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isFreeXpToTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.Scaleform.battle_entry.GlobalVarsManager.isInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isKorea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isLoginLoadedAtFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isPersonalMissionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isRoamingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowLangaugeBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowLoginRssFeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isShowServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isTradeInEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isTutorialRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tutorialID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GlobalVarsManager.isVehicleRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases, Vehicles

### gui.Scaleform.battle_entry.GlobalVarsManager.isWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GlobalVarsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.GraphicsOptimizationManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GraphicsOptimizationManager__handleGuiVisibility", 
    "_GraphicsOptimizationManager__onSettingsChanged", 
    "_GraphicsOptimizationManager__optimizationController", 
    "_dispose", 
    "_populate", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering, Resources and Configuration

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.getEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.registerOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.unregisterOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GraphicsOptimizationManager.updateOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.battle_entry.GuiGlobalSpaceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.Scaleform.battle_entry.ImageManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "loadImages", 
    "unloadImages"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ImageManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ImageManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ImageManager.loadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ImageManager.unloadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ImageManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.InputKeyMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.LoaderManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_LoaderManager__doLoadGuiImplView", 
    "_LoaderManager__doLoadSFView", 
    "_LoaderManager__guiLoader", 
    "_LoaderManager__handleViewDispose", 
    "_LoaderManager__handleViewLoaded", 
    "_LoaderManager__onWulfViewLoadError", 
    "_LoaderManager__onWulfViewLoaded", 
    "_LoaderManager__tutorialLoader", 
    "_dispose", 
    "cancelLoading", 
    "getViewLoadingItem", 
    "isModalViewLoading", 
    "isViewLoading", 
    "loadView", 
    "viewInitializationError", 
    "viewLoadCanceled", 
    "viewLoadError", 
    "viewLoaded"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadGuiImplView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, fadeParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadSFView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoadError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.LoaderManager.cancelLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.Scaleform.battle_entry.LoaderManager.getViewLoadingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.isModalViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.isViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewInitializationError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoadCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoadError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.LoaderManager.viewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.LoaderManager"
}

### gui.Scaleform.battle_entry.PopUpContainer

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.PopoverManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PopoverManager__handlerDestroyPopover", 
    "destroy", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.PopoverManager._PopoverManager__handlerDestroyPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.Scaleform.battle_entry.PopoverManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.battle_entry.PopoverManager.requestHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.battle_entry.PopoverManager.requestShowPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.PopoverManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.battle_entry.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.Scaleform.battle_entry.SCALEFORM_SWF_PATH_V3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages

### gui.Scaleform.battle_entry.ScaleformTutorialManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "onComponentDisposed", 
    "onComponentFound", 
    "onEffectCompleted", 
    "onTriggerActivated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ScaleformTutorialManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables

### gui.Scaleform.battle_entry.ScaleformTutorialManager.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ScaleformTutorialManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.SoundManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "playControlSound", 
    "playEffectSound", 
    "soundEventHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.SoundManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.SoundManager.playControlSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.SoundManager.playEffectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Battle Logic, Visual Effects, Equipment and Consumables

### gui.Scaleform.battle_entry.SoundManager.soundEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundsTypeSection, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### gui.Scaleform.battle_entry.ToolTip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ToolTip__cacheTooltipData", 
    "_ToolTip__destroyTooltipWindow", 
    "_ToolTip__onAccountBecomeNonPlayer", 
    "_ToolTip__onAppCreating", 
    "_ToolTip__onGUISpaceEntered", 
    "_dispose", 
    "_onWulfWindowStatusChanged", 
    "_populate", 
    "appLoader", 
    "getTypedTooltipDefaultBuildArgs", 
    "gui", 
    "handleKeyEvent", 
    "hide", 
    "isReadyToHandleKey", 
    "isSupportAdvanced", 
    "onCreateComplexTooltip", 
    "onCreateTypedTooltip", 
    "onCreateWulfTooltip", 
    "onHideTooltip", 
    "show", 
    "tooltipWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._ToolTip__cacheTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, tooltipID, args, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._ToolTip__destroyTooltipWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onAppCreating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._ToolTip__onGUISpaceEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip._onWulfWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.ToolTip._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.getTypedTooltipDefaultBuildArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.battle_entry.ToolTip.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.isReadyToHandleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.isSupportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.onCreateComplexTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.onCreateTypedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, args, stateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.onCreateWulfTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.onHideTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.ToolTip.tooltipWindow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.ToolTip"
}

### gui.Scaleform.battle_entry.TopWindowContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "addView", 
    "clear", 
    "removeView"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.containers.PopUpContainer"
  ]
}

### gui.Scaleform.battle_entry.TopWindowContainer.addView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TopWindowContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TopWindowContainer.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TopWindowContainer"
}

### gui.Scaleform.battle_entry.TweenManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "THRESHOLD_VALUE_IN_CURRENT_FRAME", 
    "_TweenManager__checkRequiredValues", 
    "_TweenManager__clearPlayStackElement", 
    "_TweenManager__loadTweenConstraintsXML", 
    "_TweenManager__onTweenStarted", 
    "_TweenManager__updatePosition", 
    "_dispose", 
    "_populate", 
    "checkAnimProps", 
    "createTween", 
    "disposeAll", 
    "disposeTween", 
    "isTweenInStack", 
    "pauseAllTween", 
    "playAllTween", 
    "resetAllTweens"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._TweenManager__checkRequiredValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._TweenManager__clearPlayStackElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._TweenManager__loadTweenConstraintsXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._TweenManager__onTweenStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._TweenManager__updatePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.checkAnimProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startData, deltaData, ratio)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.createTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.disposeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.disposeTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tweenOnDispose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.isTweenInStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.pauseAllTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.playAllTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.TweenManager.resetAllTweens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.TweenManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UILoggerManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_logger", 
    "onLog"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.battle_entry.UILoggerManager.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UILoggerManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.battle_entry.UtilsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_UtilsManager__isKeyboardKey", 
    "_UtilsManager__unregisterMrgs", 
    "_dispose", 
    "changeStringCasing", 
    "destroy", 
    "getAbsoluteUrl", 
    "getCharFromVirtualKey", 
    "getFirstDayOfWeek", 
    "getGUINations", 
    "getHtmlIconText", 
    "getMonthsNames", 
    "getNationIndices", 
    "getNationNames", 
    "getWeekDayNames", 
    "intToStringWithPrefixPatern", 
    "isTwelveHoursFormat", 
    "mapScaleformToVirtualKey", 
    "registerTextManager", 
    "textManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager._UtilsManager__isKeyboardKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### gui.Scaleform.battle_entry.UtilsManager._UtilsManager__unregisterMrgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.changeStringCasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, string, isUpper, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getAbsoluteUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, relativeUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getCharFromVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getFirstDayOfWeek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getGUINations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getHtmlIconText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, properties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.UtilsManager.getMonthsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, isUpper, isLower)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getNationIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getNationNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.getWeekDayNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.intToStringWithPrefixPatern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, count, fill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.isTwelveHoursFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.mapScaleformToVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.UtilsManager.registerTextManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.UtilsManager.textManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.battle_entry.UtilsManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.Scaleform.battle_entry.WindowLayer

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

### gui.Scaleform.battle_entry.collectBattleEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.battle_entry.collectBattleTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.Scaleform.battle_entry.PopoverManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **INHERITS** -> gui.Scaleform.managers.ColorSchemeManager.ColorSchemeManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsColors (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__set3DFlagsEmblem (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleColorSchemeManager._BattleColorSchemeManager__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.battle_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleEntry - **INHERITS** -> gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.handleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._BattleEntry__getCursorFromContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._setup (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.battle_entry.AppEntry - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.battle_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.DefaultContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.battle_entry.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.battle_entry.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.stop (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.start (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.handleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleGameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleGameInputMgr.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.PopUpContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.TweenManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._TweenManager__updatePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.playAllTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.checkAnimProps (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._TweenManager__loadTweenConstraintsXML (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._TweenManager__clearPlayStackElement (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.resetAllTweens (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.disposeAll (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._TweenManager__checkRequiredValues (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.isTweenInStack (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.pauseAllTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager._TweenManager__onTweenStarted (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.disposeTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TweenManager.createTween (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.DAAPIRootBridge._onSWFInited (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.DAAPIRootBridge.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.DAAPIRootBridge - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.DAAPIRootBridge.setPyScript (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.unregisterOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.getEnable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.updateOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.registerOptimizationArea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GraphicsOptimizationManager.isOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getGUINations (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.registerTextManager (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager._UtilsManager__unregisterMrgs (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.UtilsManager.textManager (Runtime property descriptor)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getNationNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getNationIndices (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager._UtilsManager__isKeyboardKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.destroy (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.battle_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UtilsManager.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.battle_entry.UILoggerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.UILoggerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.battle_entry - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.battle_entry.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.battle_entry.GlobalVarsManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isWalletAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isShowLoginRssFeed (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isLoginLoadedAtFirstTime (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isRoamingEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isTutorialRunning (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isShowServerStats (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.getLocaleOverride (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isTradeInEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isKorea (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isChina (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isShowLangaugeBar (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isAsia (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isDevelopment (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isFreeXpToTankman (Runtime class dictionary)
- gui.Scaleform.battle_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.GlobalVarsManager.isInRoaming (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager - **INHERITS** -> gui.Scaleform.managers.voice_chat.BaseVoiceChatManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.BattleVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitErrorMessage (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleVoiceChatManager._onViewAdded (Runtime class dictionary)
- gui.Scaleform.battle_entry.BattleVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.BattleVoiceChatManager._showChatInitSuccessMessage (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.isReadyToHandleKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._ToolTip__onAppCreating (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._ToolTip__destroyTooltipWindow (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._ToolTip__onGUISpaceEntered (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.hide (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_PROPERTY** -> gui.Scaleform.battle_entry.ToolTip.tooltipWindow (Runtime property descriptor)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._onWulfWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.getTypedTooltipDefaultBuildArgs (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.isSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.battle_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ToolTip._ToolTip__cacheTooltipData (Runtime class dictionary)
- gui.Scaleform.battle_entry - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.battle_entry.CursorManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager._CursorManager__saveDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.show (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.attachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.detachCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.resetMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.hide (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.syncCursor (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager._CursorManager__setSFMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager.setCursorForced (Runtime class dictionary)
- gui.Scaleform.battle_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.CursorManager._CursorManager__restoreDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.SoundManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.SoundManager.playControlSound (Runtime class dictionary)
- gui.Scaleform.battle_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.SoundManager.playEffectSound (Runtime class dictionary)
- gui.Scaleform.battle_entry.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.battle_entry.TopWindowContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.PopUpContainer (Runtime class __bases__)
- gui.Scaleform.battle_entry.TopWindowContainer - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TopWindowContainer.addView (Runtime class dictionary)
- gui.Scaleform.battle_entry.TopWindowContainer - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TopWindowContainer.removeView (Runtime class dictionary)
- gui.Scaleform.battle_entry.TopWindowContainer - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.TopWindowContainer.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContainerManager - **INHERITS** -> gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.battle_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.battle_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.battle_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.battle_entry.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.battle_entry - **IMPORTS** -> BigWorld (Runtime module namespace reference)