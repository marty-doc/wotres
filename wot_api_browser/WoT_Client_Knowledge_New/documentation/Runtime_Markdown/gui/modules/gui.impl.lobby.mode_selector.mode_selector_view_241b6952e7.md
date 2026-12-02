# gui.impl.lobby.mode_selector.mode_selector_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.mode_selector_view
- **Objects:** 240
- **Updated:** 2026-12-02 11:12:43

## Objects

### gui.impl.lobby.mode_selector.mode_selector_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/mode_selector_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "BattlePassCompletedTooltipView", 
    "BattlePassInProgressTooltipView", 
    "BrokenPromiseError", 
    "CachedBlur", 
    "EVENT_BUS_SCOPE", 
    "FullscreenModeSelectorEvent", 
    "IAppLoader", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IWinbackController", 
    "LoadViewEvent", 
    "MODE_SELECTOR_SOUND_SPACE", 
    "ModeSelectorDataProvider", 
    "ModeSelectorModel", 
    "ModeSelectorTooltipsConstants", 
    "ModeSelectorView", 
    "ModeSubSelectorEvent", 
    "POP_UP_CRITERIA", 
    "QUEUE_TYPE", 
    "R", 
    "SFViewLoadParams", 
    "SimpleTooltipContent", 
    "SimplyFormatTooltipView", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "WinbackLeaveModePopoverView", 
    "WindowLayer", 
    "_BACKGROUND_ALPHA", 
    "_CONTENT_TOOLTIPS_KEY", 
    "_R_BACKPORT_TOOLTIP", 
    "_R_SIMPLE_TOOLTIP", 
    "_SIMPLE_TOOLTIPS_KEY", 
    "_SIMPLE_TOOLTIP_IDS", 
    "_getTooltipByContentIdMap", 
    "_logger", 
    "adisp", 
    "await_callback", 
    "backport", 
    "collectModeSelectorTooltips", 
    "createAndLoadBackportTooltipWindow", 
    "createSimpleIconTooltip", 
    "createSimpleTooltip", 
    "dependency", 
    "events", 
    "forwardAsFuture", 
    "g_eventBus", 
    "isHeaderNavigationPossible", 
    "logging", 
    "partial", 
    "registerModeSelectorTooltips", 
    "saveBattlePassStateForItems", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassCompletedTooltipView__battlePass", 
    "_BattlePassCompletedTooltipView__isAvailableTankmen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shopPackages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointsByMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, rewardsList, level, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameMode, externapPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, availableBPTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._customBattleTypeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._hasRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.BrokenPromiseError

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.FullscreenModeSelectorEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Entities and Components

### gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader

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

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.mode_selector.mode_selector_view.LoadViewEvent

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.MODE_SELECTOR_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "MAX_COLUMN_SIZE", 
    "_ModeSelectorDataProvider__createItems", 
    "_ModeSelectorDataProvider__getItems", 
    "_ModeSelectorDataProvider__initializeItem", 
    "_ModeSelectorDataProvider__lobbyContext", 
    "_ModeSelectorDataProvider__onServerSettingsChange", 
    "_clearItem", 
    "_clearItems", 
    "_getModeSelectorLegacyItem", 
    "_getSelectedItem", 
    "_initializeModeSelectorItems", 
    "_items", 
    "_onCardChangeHandler", 
    "_updateItems", 
    "_updateItemsPosition", 
    "_updateSelection", 
    "dispose", 
    "forceRefresh", 
    "getItemByIndex", 
    "hasNewIndicator", 
    "isDemoButtonEnabled", 
    "isDemonstrator", 
    "itemList", 
    "onListChanged", 
    "onPrbEntitySwitched", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getModeSelectorLegacyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeName, selectorItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getSelectedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._initializeModeSelectorItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._onCardChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItemsPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.forceRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.getItemByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.hasNewIndicator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemoButtonEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemonstrator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.itemList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getAreWidgetsVisible", 
    "getCardList", 
    "getCardListType", 
    "getIsContentVisible", 
    "getIsMapSelectionEnabled", 
    "getIsMapSelectionVisible", 
    "onInfoClicked", 
    "onItemClicked", 
    "onShowMapSelectionClicked", 
    "onShowWidgetsClicked", 
    "setAreWidgetsVisible", 
    "setCardList", 
    "setIsContentVisible", 
    "setIsMapSelectionEnabled", 
    "setIsMapSelectionVisible"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getAreWidgetsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsContentVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setAreWidgetsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsContentVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ModeSelectorView__appLoader", 
    "_ModeSelectorView__dataProviderListChangeHandler", 
    "_ModeSelectorView__gui", 
    "_ModeSelectorView__handleEscape", 
    "_ModeSelectorView__handleHeaderNavigation", 
    "_ModeSelectorView__infoClickHandler", 
    "_ModeSelectorView__itemClickHandler", 
    "_ModeSelectorView__lobbyContext", 
    "_ModeSelectorView__onExternalBackgroundAlphaChange", 
    "_ModeSelectorView__restoreGraphics", 
    "_ModeSelectorView__showMapSelectionClickHandler", 
    "_ModeSelectorView__showWidgetsClickHandler", 
    "_ModeSelectorView__updateClickProcessing", 
    "_ModeSelectorView__updateContentVisibility", 
    "_ModeSelectorView__updateViewModel", 
    "_ModeSelectorView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_areWidgetsVisible", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "close", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "inputManager", 
    "layoutID", 
    "refresh", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__infoClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__itemClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__restoreGraphics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Graphics and Rendering, Store and Purchases

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateClickProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateContentVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.inputManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ModeSubSelectorEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_VISIBILITY", 
    "CLICK_PROCESSING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.mode_selector.mode_selector_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, body, note, alert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.VIEW_ALIAS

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.mode_selector_view.ViewStatus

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_WinbackLeaveModePopoverView__onClick", 
    "_WinbackLeaveModePopoverView__updateBulletSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "_winbackController", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.WindowLayer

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

### gui.impl.lobby.mode_selector.mode_selector_view._BACKGROUND_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view._CONTENT_TOOLTIPS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

contentTooltipsMap

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view._R_BACKPORT_TOOLTIP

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view._R_SIMPLE_TOOLTIP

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.mode_selector.mode_selector_view._SIMPLE_TOOLTIPS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

simpleTooltipIds

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view._getTooltipByContentIdMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.mode_selector.mode_selector_view.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.mode_selector.mode_selector_view.collectModeSelectorTooltips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.createAndLoadBackportTooltipWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.mode_selector.mode_selector_view.createSimpleIconTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.createSimpleTooltip

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.isHeaderNavigationPossible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.registerModeSelectorTooltips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (simpleTooltipIds, contentTooltipsMap)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.saveBattlePassStateForItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.mode_selector.mode_selector_view.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassCompletedTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__updateBulletSetting (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._WinbackLeaveModePopoverView__onClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.WinbackLeaveModePopoverView._getEvents (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItemsPosition (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__getItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.getItemByIndex (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemonstrator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__initializeItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.hasNewIndicator (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._ModeSelectorDataProvider__createItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.forceRefresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._updateSelection (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.isDemoButtonEnabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._initializeModeSelectorItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.dispose (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getModeSelectorLegacyItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItem (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.select (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._clearItems (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider._onCardChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorDataProvider.itemList (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setCardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getAreWidgetsVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsContentVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setAreWidgetsVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsContentVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getIsMapSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.setIsMapSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorModel.getCardListType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.FullscreenModeSelectorEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.inputManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.close (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__infoClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showMapSelectionClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__dataProviderListChangeHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateClickProcessing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__itemClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__showWidgetsClickHandler (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__restoreGraphics (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._finalize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__updateContentVisibility (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__handleEscape (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView.refresh (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.ModeSelectorView._ModeSelectorView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.mode_selector_view.SimplyFormatTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.mode_selector_view.ModeSubSelectorEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)