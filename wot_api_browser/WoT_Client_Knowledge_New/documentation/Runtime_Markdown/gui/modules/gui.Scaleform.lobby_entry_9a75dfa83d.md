# gui.Scaleform.lobby_entry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.lobby_entry
- **Objects:** 350
- **Updated:** 2026-12-02 11:03:41

## Objects

### gui.Scaleform.lobby_entry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/lobby_entry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ADVANCED_COMPLEX_TOOLTIPS", 
    "AppEntry", 
    "BaseStateObserver", 
    "BigWorld", 
    "CacheManager", 
    "ColorSchemeManager", 
    "ContainerManager", 
    "ContextMenuManager", 
    "CursorManager", 
    "DefaultContainer", 
    "EVENT_BUS_SCOPE", 
    "EventLogManager", 
    "GUICommonEvent", 
    "GameInputMgr", 
    "GlobalVarsManager", 
    "GraphicsOptimizationManager", 
    "GuiGlobalSpaceID", 
    "IGuiLoader", 
    "ImageManager", 
    "LOBBY_REQUIRED_LIBRARIES", 
    "LoaderManager", 
    "LobbyEntry", 
    "LobbyStateMachine", 
    "LobbyVoiceChatManager", 
    "NavigationEvent", 
    "PopUpContainer", 
    "PopoverManager", 
    "R", 
    "SCALEFORM_SWF_PATH_V3", 
    "SFViewLoadParams", 
    "ScaleformTutorialManager", 
    "ScopeTemplates", 
    "ShowingStatus", 
    "SoundManager", 
    "SubhangarObserver", 
    "ToolTip", 
    "TweenManager", 
    "UILoggerManager", 
    "UntrackedState", 
    "UtilsManager", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "WindowLayer", 
    "_UntrackedStateForwardedParams", 
    "_UntrackedStateObserver", 
    "_logger", 
    "absolute_import", 
    "collectLobbyTooltipsBuilders", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "getLogger", 
    "namedtuple", 
    "typing", 
    "uniprof"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry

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

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onAppResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onMainWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry._AppEntry__onScreenResolutionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry._addGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry._createCacheManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.AppEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry._createGameInputManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.AppEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.AppEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.AppEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.AppEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry._removeGameCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.appNS

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.blurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownLayer, blurAnimRepeatCount, blurRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.cacheManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.colorManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.containerManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.contextMenuManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.AppEntry.ctrlModeFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.cursorMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.eventLogMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry.fireEventAfterInitialization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry.gameInputManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.AppEntry.getBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.getToolTipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.graphicsOptimizationManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.AppEntry.imageManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.initialized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.loaderManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.onAsInitializationCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.popoverManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.printObjectsReport

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setCacheMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setColorSchemeMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setContainerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setContextMenuMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.AppEntry.setCursorMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.AppEntry.setGameInputMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.AppEntry.setGlobalVarsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.AppEntry.setImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setLoaderMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setMouseEventsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.lobby_entry.AppEntry.setPopoverMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setSoundMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setTextMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.AppEntry.setTooltipMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setTutorialMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setTweenMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setUILoggerMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.AppEntry.setUtilsMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.setVoiceChatMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.AppEntry.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.tutorialManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.unblurBackgroundViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

### gui.Scaleform.lobby_entry.AppEntry.updateScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.updateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, w, h, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.updateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipData, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.utilsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.varsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.AppEntry.voiceChatManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.AppEntry.waitingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.AppEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.ColorSchemeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.lobby_entry.ColorSchemeManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager._makeAdjustTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager._makeRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager._packRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rgba)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager.getColorGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager.getIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager.getRGBA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ColorSchemeManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ColorSchemeManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ContextMenuManager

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__disposeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__isMenuActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__onKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._onOptionsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager._sendOptionsToFlash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

### gui.Scaleform.lobby_entry.ContextMenuManager.getCurrentHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager.pyHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.ContextMenuManager.requestOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handlerType, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.Scaleform.lobby_entry.ContextMenuManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ContextMenuManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.DefaultContainer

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.DefaultContainer._onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.DefaultContainer"
}

### gui.Scaleform.lobby_entry.DefaultContainer._setMainView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyView)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.DefaultContainer"
}

### gui.Scaleform.lobby_entry.EventLogManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EventLogManager__addPackageToSendList", 
    "_EventLogManager__encodeEvent", 
    "_EventLogManager__sendPackageToServer", 
    "_EventLogManager__sendSavedPackageToServer", 
    "_populate", 
    "destroy", 
    "logEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__addPackageToSendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, Resources and Configuration

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__encodeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subSystemType, eventType, uiid, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendPackageToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendSavedPackageToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.Scaleform.lobby_entry.EventLogManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.EventLogManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.EventLogManager.logEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subSystemType, eventType, uiid, arg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.EventLogManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.GameInputMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_clearChatKeyHandlers", 
    "_dispose", 
    "_getCurrentChatKey", 
    "_populate", 
    "_setupChatKeyHandlers", 
    "addEscapeListener", 
    "bwProto", 
    "handleGlobalKeyEvent", 
    "removeEscapeListener", 
    "updateChatKeyHandlers"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.GameInputMgr._clearChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.lobby_entry.GameInputMgr._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.GameInputMgr._getCurrentChatKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### gui.Scaleform.lobby_entry.GameInputMgr._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.GameInputMgr._setupChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.lobby_entry.GameInputMgr.addEscapeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.lobby_entry.GameInputMgr.handleGlobalKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keyCode, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Controls and Input, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.GameInputMgr.removeEscapeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### gui.Scaleform.lobby_entry.GameInputMgr.updateChatKeyHandlers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GameInputMgr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Social Features and Communication

### gui.Scaleform.lobby_entry.GlobalVarsManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.getLocaleOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.GlobalVarsManager.isAsia

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isChina

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isDevelopment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isFreeXpToTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.lobby_entry.GlobalVarsManager.isInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isKorea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isLoginLoadedAtFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isPersonalMissionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isRoamingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLangaugeBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLoginRssFeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isShowServerStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isTradeInEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isTutorialRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tutorialID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GlobalVarsManager.isVehicleRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.Scaleform.lobby_entry.GlobalVarsManager.isWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GlobalVarsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager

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

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.getEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.registerOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.switchOptimizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.unregisterOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GraphicsOptimizationManager.updateOptimizationArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optimizationID, x, y, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.GraphicsOptimizationManager"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.GuiGlobalSpaceID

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables

### gui.Scaleform.lobby_entry.ImageManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ImageManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ImageManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ImageManager.loadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ImageManager.unloadImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ImageManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LoaderManager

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadGuiImplView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, fadeParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.LoaderManager.cancelLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.LoaderManager.getViewLoadingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.isModalViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.isViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.viewInitializationError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoadCanceled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoadError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LoaderManager.viewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, viewName, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LoaderManager"
}

### gui.Scaleform.lobby_entry.LobbyEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_LobbyEntry__finiLSM", 
    "_LobbyEntry__getWaitingFromContainer", 
    "_LobbyEntry__initLSM", 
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
    "loadView", 
    "stateMachine", 
    "waitingManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.application.AppEntry"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__finiLSM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__getWaitingFromContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__initLSM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createCacheManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createColorSchemeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createContainerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createContextMenuManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.LobbyEntry._createCursorManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createEventLogMgr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.LobbyEntry._createGameInputManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.LobbyEntry._createGlobalVarsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createGraphicsOptimizationManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### gui.Scaleform.lobby_entry.LobbyEntry._createImageManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createLoaderManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createPopoverManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createToolTipManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createTutorialManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createTweenManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createUILoggerManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.LobbyEntry._createUtilsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._createVoiceChatManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.LobbyEntry._getRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._loadWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry._setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry.afterCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry.beforeDelete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadParams, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

### gui.Scaleform.lobby_entry.LobbyEntry.stateMachine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyEntry.waitingManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyEntry"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking

### gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.LobbyStateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.lobby_entry.LobbyStateMachine.addHistoryRemovableStateSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.addNavigationTransitionFromParent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.addStateConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.Scaleform.lobby_entry.LobbyStateMachine.addTransitionConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.Scaleform.lobby_entry.LobbyStateMachine.backNavigationDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.Scaleform.lobby_entry.LobbyStateMachine.findOwningSubtree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.getEmptyStateInSubtreeOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.getNonEmptyEnteredStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.getRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getStateFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

### gui.Scaleform.lobby_entry.LobbyStateMachine.getUntrackedStateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.LobbyStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.removeSubtreePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.visibleRouteInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyStateMachine.visibleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.LobbyStateMachine"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._onViewAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager"
}

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitErrorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitSuccessMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.LobbyVoiceChatManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.Scaleform.lobby_entry.NavigationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.PopUpContainer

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.PopoverManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.PopoverManager._PopoverManager__handlerDestroyPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.Scaleform.lobby_entry.PopoverManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.lobby_entry.PopoverManager.requestHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.lobby_entry.PopoverManager.requestShowPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.PopoverManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.lobby_entry.SCALEFORM_SWF_PATH_V3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.lobby_entry.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.lobby_entry.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.SFViewLoadParams"
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ScaleformTutorialManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager"
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentFound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, viewTutorialId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager"
}

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onEffectCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, effectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### gui.Scaleform.lobby_entry.ScaleformTutorialManager.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentId, triggerId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ScaleformTutorialManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ShowingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.ShowingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ShowingStatus"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.SoundManager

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.SoundManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.SoundManager.playControlSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### gui.Scaleform.lobby_entry.SoundManager.playEffectSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Visual Effects, Equipment and Consumables

### gui.Scaleform.lobby_entry.SoundManager.soundEventHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundsTypeSection, state, eventType, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SoundManager"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### gui.Scaleform.lobby_entry.SubhangarObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SubhangarObserver__configureSubHangars", 
    "_SubhangarObserver__hangarSpace", 
    "_SubhangarObserver__navigationsFinished", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__configureSubHangars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__navigationsFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.SubhangarObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.SubhangarObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.Scaleform.lobby_entry.TweenManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__checkRequiredValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__clearPlayStackElement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, element)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__loadTweenConstraintsXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__onTweenStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._TweenManager__updatePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.checkAnimProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startData, deltaData, ratio)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.createTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.disposeAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.disposeTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tweenOnDispose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.isTweenInStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tween)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.pauseAllTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.playAllTween

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.TweenManager.resetAllTweens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.TweenManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UILoggerManager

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.UILoggerManager.onLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UILoggerManager"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.UntrackedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LOAD_PARAMS_KEY", 
    "_onEntered", 
    "_onExited", 
    "getParamsExitedWith", 
    "getViewKey", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.UntrackedState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.UntrackedState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.UntrackedState.getParamsExitedWith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.UntrackedState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState"
}

### gui.Scaleform.lobby_entry.UntrackedState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UntrackedState"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry.UtilsManager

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__isKeyboardKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__unregisterMrgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.changeStringCasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, string, isUpper, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getAbsoluteUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, relativeUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getCharFromVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getFirstDayOfWeek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getGUINations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getHtmlIconText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, properties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.UtilsManager.getMonthsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, isUpper, isLower)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getNationIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getNationNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.getWeekDayNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.intToStringWithPrefixPatern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, count, fill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.isTwelveHoursFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.mapScaleformToVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.UtilsManager.registerTextManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.UtilsManager.textManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry.UtilsManager"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.lobby_entry.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.lobby_entry.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.lobby_entry.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry.ViewFlags"
}

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_UntrackedStateForwardedParams(loadParams, args, kwargs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "kwargs", 
    "loadParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _UntrackedStateForwardedParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _UntrackedStateForwardedParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.kwargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateForwardedParams"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._UntrackedStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.lobby_entry._UntrackedStateObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### gui.Scaleform.lobby_entry._logger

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

### gui.Scaleform.lobby_entry.collectLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.lobby_entry.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.Scaleform.lobby_entry.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.lobby_entry.PopoverManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.lobby_entry.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ViewFlags - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.BaseStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.BaseStateObserver.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.BaseStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.loadParams (Runtime property descriptor)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._make (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.args (Runtime property descriptor)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._replace (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams._asdict (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateForwardedParams - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry._UntrackedStateForwardedParams.kwargs (Runtime property descriptor)
- gui.Scaleform.lobby_entry.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.lobby_entry.PopUpContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.ViewContainer (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GuiGlobalSpaceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.lobby_entry.NavigationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.NavigationEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.DefaultContainer - **INHERITS** -> gui.Scaleform.framework.managers.containers.SingleViewContainer (Runtime class __bases__)
- gui.Scaleform.lobby_entry.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.DefaultContainer._onViewCreated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.DefaultContainer - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.DefaultContainer._setMainView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.lobby_entry.UILoggerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UILoggerManagerMeta.UILoggerManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UILoggerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UILoggerManager.onLog (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.lobby_entry._UntrackedStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.Scaleform.lobby_entry._UntrackedStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry._UntrackedStateObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry._UntrackedStateObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry._UntrackedStateObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.lobby_entry - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isWalletAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLoginRssFeed (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isLoginLoadedAtFirstTime (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isRoamingEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isTutorialRunning (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isShowServerStats (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.getLocaleOverride (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isTradeInEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isKorea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isChina (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isShowLangaugeBar (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isAsia (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isDevelopment (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isFreeXpToTankman (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GlobalVarsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GlobalVarsManager.isInRoaming (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.SoundManagerMeta.SoundManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SoundManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SoundManager.soundEventHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SoundManager.playControlSound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SoundManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SoundManager.playEffectSound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **INHERITS** -> gui.Scaleform.framework.application.AppEntry (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.LobbyEntry.stateMachine (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.LobbyEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__getWaitingFromContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__initLSM (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._setup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._LobbyEntry__finiLSM (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager - **INHERITS** -> gui.Scaleform.managers.voice_chat.BaseVoiceChatManager (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitErrorMessage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyVoiceChatManager._onViewAdded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyVoiceChatManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyVoiceChatManager._showChatInitSuccessMessage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ShowingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ShowingStatus - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ShowingStatus._member_type_ (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TutorialManagerMeta.TutorialManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ScaleformTutorialManager.onEffectCompleted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentFound (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ScaleformTutorialManager.onComponentDisposed (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ScaleformTutorialManager.onTriggerActivated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ScaleformTutorialManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ScaleformTutorialManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.lobby_entry.AppEntry - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ApplicationMeta.ApplicationMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setTutorialMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createTutorialManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.cursorMgr (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setVoiceChatMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setContextMenuMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createCacheManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createContainerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createManagers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createTweenManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.detachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createGlobalVarsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.syncCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.imageManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.beforeDelete (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.voiceChatManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setGameInputMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.tutorialManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.loaderManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.printObjectsReport (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setTooltipMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.gameInputManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.waitingManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.containerManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createColorSchemeManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createContextMenuManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.popoverManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._addGameCallbacks (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.ctrlModeFlags (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.colorManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createImageManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setTweenMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._setup (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.unblurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.fireEventAfterInitialization (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createGameInputManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.getToolTipMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.getBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.graphicsOptimizationManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createUtilsManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.afterCreate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setGlobalVarsMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.attachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._removeGameCallbacks (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setTextMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setUILoggerMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setColorSchemeMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.initialized (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.soundManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setCursorMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._AppEntry__onScreenResolutionChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setLoaderMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setEventLogMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.utilsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.varsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createVoiceChatManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createToolTipManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.blurBackgroundViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.updateScale (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createLoaderManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._loadWaiting (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.updateTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setContainerMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setUtilsMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.onAsInitializationCompleted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.eventLogMgr (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createUILoggerManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createCursorManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.cacheManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.active (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setSoundMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setCacheMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createPopoverManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createGraphicsOptimizationManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._createSoundManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setMouseEventsEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._getRequiredLibraries (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._AppEntry__onMainWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry._AppEntry__onAppResolutionChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.appNS (Runtime property descriptor)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.updateStage (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.AppEntry.setPopoverMgr (Runtime class dictionary)
- gui.Scaleform.lobby_entry.AppEntry - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.AppEntry.contextMenuManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.UtilsManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getGUINations (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.registerTextManager (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__unregisterMrgs (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.UtilsManager.textManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getNationNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getNationIndices (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager._UtilsManager__isKeyboardKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UtilsManager.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.configure (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.stop (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._process (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.post (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.addState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.start (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LobbyStateMachine - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendPackageToServer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__encodeEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager.logEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__addPackageToSendList (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager.destroy (Runtime class dictionary)
- gui.Scaleform.lobby_entry.EventLogManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.EventLogManager._EventLogManager__sendSavedPackageToServer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TweenManagerMeta.TweenManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._TweenManager__updatePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.playAllTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.checkAnimProps (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._TweenManager__loadTweenConstraintsXML (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._TweenManager__clearPlayStackElement (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.resetAllTweens (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.disposeAll (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._TweenManager__checkRequiredValues (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.isTweenInStack (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.pauseAllTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager._TweenManager__onTweenStarted (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.disposeTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.TweenManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.TweenManager.createTween (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__configureSubHangars (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver.onExitState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver.onEnterState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver._SubhangarObserver__navigationsFinished (Runtime class dictionary)
- gui.Scaleform.lobby_entry.SubhangarObserver - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.SubhangarObserver.isObservingState (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GraphicsOptimizationManagerMeta.GraphicsOptimizationManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.unregisterOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.getEnable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.updateOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.switchOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager._GraphicsOptimizationManager__handleGuiVisibility (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.registerOptimizationArea (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GraphicsOptimizationManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GraphicsOptimizationManager.isOptimizationEnabled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContextMenuManagerMeta.ContextMenuManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.getCurrentHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._onOptionsChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.onHide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.requestOptions (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._sendOptionsToFlash (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__isMenuActive (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__onKeyDown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager._ContextMenuManager__disposeHandler (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContextMenuManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContextMenuManager.pyHide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **INHERITS** -> gui.Scaleform.framework.entities.abstract.GameInputManagerMeta.GameInputManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr.updateChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr.addEscapeListener (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr._setupChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr._clearChatKeyHandlers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr.handleGlobalKeyEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr.removeEscapeListener (Runtime class dictionary)
- gui.Scaleform.lobby_entry.GameInputMgr - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.GameInputMgr._getCurrentChatKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ImageManagerMeta.ImageManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ImageManager.loadImages (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ImageManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ImageManager.unloadImages (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ImageManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ImageManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.lobby_entry.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UntrackedState.serializeParams (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UntrackedState.getViewKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UntrackedState._onExited (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UntrackedState.getParamsExitedWith (Runtime class dictionary)
- gui.Scaleform.lobby_entry.UntrackedState - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.UntrackedState._onEntered (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.LoaderManagerMeta.LoaderManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.viewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadGuiImplView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.isModalViewLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.viewLoadError (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.loadView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.isViewLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.viewLoadCanceled (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.getViewLoadingItem (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.cancelLoading (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager.viewInitializationError (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__doLoadSFView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__handleViewDispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.LoaderManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.LoaderManager._LoaderManager__onWulfViewLoadError (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.lobby_entry.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.lobby_entry.GUICommonEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ToolTip - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ToolTipMgrMeta.ToolTipMgrMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.onCreateComplexTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.onHideTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.isReadyToHandleKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAppCreating (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._ToolTip__destroyTooltipWindow (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._ToolTip__onGUISpaceEntered (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.hide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._ToolTip__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.ToolTip.tooltipWindow (Runtime property descriptor)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._onWulfWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.getTypedTooltipDefaultBuildArgs (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.onCreateWulfTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.isSupportAdvanced (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip.onCreateTypedTooltip (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ToolTip - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ToolTip._ToolTip__cacheTooltipData (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.lobby_entry.CacheManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.CacheManagerMeta.CacheManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.CacheManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CacheManager.getSettings (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.lobby_entry.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.lobby_entry.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.lobby_entry.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.lobby_entry.ContainerManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ContainerManagerMeta.ContainerManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContainerManager - **INHERITS** -> gui.Scaleform.framework.managers.containers.IContainerManager (Runtime class __bases__)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.load (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.isViewCreated (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.getView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.closePopUps (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.destroyViews (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.loadChain (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoadInit (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.showContainers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._dispose (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.isModalViewsIsExists (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.isViewInCache (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addViewToCache (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.registerViewContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__addLoadingView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.isViewAvailable (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.setVisibleLayers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.clear (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.isContainerShown (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.getContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.getVisibleLayers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.unregisterViewContainer (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__showAndInitializeView (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.hideContainers (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager._ContainerManager__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.lobby_entry.ContainerManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.ContainerManager.getViewByKey (Runtime class dictionary)
- gui.Scaleform.lobby_entry - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.lobby_entry.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.lobby_entry.CursorManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta (Runtime class __bases__)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager._CursorManager__saveDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.show (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.attachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager._populate (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.detachCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.resetMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.hide (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.syncCursor (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager._CursorManager__setSFMousePosition (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager.setCursorForced (Runtime class dictionary)
- gui.Scaleform.lobby_entry.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.lobby_entry.CursorManager._CursorManager__restoreDeviceMousePosition (Runtime class dictionary)