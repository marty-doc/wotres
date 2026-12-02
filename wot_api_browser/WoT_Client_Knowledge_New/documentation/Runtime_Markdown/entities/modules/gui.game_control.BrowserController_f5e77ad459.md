# gui.game_control.BrowserController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.BrowserController
- **Objects:** 160
- **Updated:** 2026-12-02 11:05:08

## Objects

### gui.game_control.BrowserController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/BrowserController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BROWSER", 
    "BigWorld", 
    "BrowserController", 
    "BrowserEvent", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI_SETTINGS", 
    "IAppLoader", 
    "IBrowserController", 
    "LoadViewEvent", 
    "SFViewLoadParams", 
    "SequenceIDGenerator", 
    "SoftException", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "Waiting", 
    "WebBrowser", 
    "_getGlobalFilters", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "getViewName", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BROWSER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SIZE", 
    "VIDEO_SIZE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_BrowserController__clearCallbacks", 
    "_BrowserController__createBrowser", 
    "_BrowserController__createDone", 
    "_BrowserController__isCreatingBrowser", 
    "_BrowserController__showBrowser", 
    "_BrowserController__stop", 
    "_BrowserController__tryCreateNextPendingBrowser", 
    "addFilterHandler", 
    "delBrowser", 
    "fini", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "nextBrowserID", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBrowserController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID, browser, incDelayedCreation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__createBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__createDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__isCreatingBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController._BrowserController__tryCreateNextPendingBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.BrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.nextBrowserID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.BrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.BrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.BrowserEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "BROWSER_CREATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.BrowserController.IAppLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.game_control.BrowserController.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.LoadViewEvent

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.BrowserController.SFViewLoadParams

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.BrowserController.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SFViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.BrowserController.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.BrowserController.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.BrowserController.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.BrowserController.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "_WebBrowser__getBrowserKeyHandler", 
    "_WebBrowser__isValidTitle", 
    "_WebBrowser__onAudioStatusChanged", 
    "_WebBrowser__onChangeAddressBar", 
    "_WebBrowser__onConsoleMessage", 
    "_WebBrowser__onCursorUpdated", 
    "_WebBrowser__onDestroy", 
    "_WebBrowser__onJsHostQuery", 
    "_WebBrowser__onLoadEnd", 
    "_WebBrowser__onLoadStart", 
    "_WebBrowser__onLoadingStateChange", 
    "_WebBrowser__onReady", 
    "_WebBrowser__onReadyToShowContent", 
    "_WebBrowser__onResized", 
    "_WebBrowser__onTextureStateChanged", 
    "_WebBrowser__onTitleChange", 
    "addFilter", 
    "allowMiddleClick", 
    "allowMouseWheel", 
    "allowRightClick", 
    "baseUrl", 
    "browserAction", 
    "browserDown", 
    "browserFocusOut", 
    "browserMove", 
    "browserUp", 
    "changeTitle", 
    "create", 
    "cursor", 
    "destroy", 
    "executeJavascript", 
    "filterNavigation", 
    "focus", 
    "handleKeyEvent", 
    "hasBrowser", 
    "height", 
    "id", 
    "ignoreAltKey", 
    "ignoreCtrlClick", 
    "ignoreKeyEvents", 
    "ignoreShiftClick", 
    "initializationUrl", 
    "invalidateView", 
    "isAudioPlaying", 
    "isFocused", 
    "isNavigationComplete", 
    "isReady", 
    "isSuccessfulLoad", 
    "navigate", 
    "navigateBack", 
    "navigateForward", 
    "navigateStop", 
    "onBrowserHide", 
    "onBrowserShow", 
    "onResourceLoadRequest", 
    "ready", 
    "refresh", 
    "removeFilter", 
    "sendEvent", 
    "sendMessage", 
    "setAllowAutoLoadingScreen", 
    "setDisabledKeys", 
    "setIsAudioMutable", 
    "skipEscape", 
    "unfocus", 
    "updateInterval", 
    "updateSize", 
    "url", 
    "useSpecialKeys", 
    "width"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__getBrowserKeyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isKeyDown, isAltDown, isShiftDown, isCtrlDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__isValidTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onAudioStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlaying)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onChangeAddressBar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onConsoleMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, message, lineNumber, source, viewId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onCursorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cursor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onJsHostQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadingStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLoading)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onReadyToShowContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onTextureStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Graphics and Rendering

### gui.game_control.BrowserController.WebBrowser._WebBrowser__onTitleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.addFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.allowMiddleClick

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.allowMouseWheel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### gui.game_control.BrowserController.WebBrowser.allowRightClick

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.baseUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.browserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.browserDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.browserFocusOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.browserMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.browserUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.changeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.cursor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.executeJavascript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, script, frame)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.filterNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.focus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.game_control.BrowserController.WebBrowser.hasBrowser

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.height

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.ignoreAltKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.ignoreCtrlClick

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.ignoreKeyEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.game_control.BrowserController.WebBrowser.ignoreShiftClick

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.initializationUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.invalidateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** User Interface, Equipment and Consumables, Security and Validation

### gui.game_control.BrowserController.WebBrowser.isAudioPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.isFocused

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.isNavigationComplete

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.isSuccessfulLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.navigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.navigateBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.navigateForward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.navigateStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.onBrowserHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.onBrowserShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needRefresh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.onResourceLoadRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.BrowserController.WebBrowser.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.refresh

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.removeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.sendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.BrowserController.WebBrowser.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.setAllowAutoLoadingScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.BrowserController.WebBrowser.setDisabledKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.setIsAudioMutable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAudioMutable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.skipEscape

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.unfocus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.updateSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.useSpecialKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController.WebBrowser.width

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.BrowserController.WebBrowser"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController._getGlobalFilters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.BrowserController._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.BrowserController.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.BrowserController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.BrowserController.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.BrowserController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.BrowserController - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.BrowserController.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.load (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **INHERITS** -> skeletons.gui.game_control.IBrowserController (Runtime class __bases__)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.load (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.nextBrowserID (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.fini (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.onDisconnected (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__tryCreateNextPendingBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.onLobbyInited (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__createBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__showBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__createDone (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__stop (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__clearCallbacks (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserController - **DECLARES_METHOD** -> gui.game_control.BrowserController.BrowserController._BrowserController__isCreatingBrowser (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.cancelCallback (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.isOpened (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.rollback (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.show (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.isResumeLocked (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.snapshort (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.close (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.hide (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.resume (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.isSuspended (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.isVisible (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.suspend (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.getWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting.getWaitingView (Runtime class dictionary)
- gui.game_control.BrowserController.Waiting - **DECLARES_METHOD** -> gui.game_control.BrowserController.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.game_control.BrowserController.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.BrowserController.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.game_control.BrowserController.SequenceIDGenerator - **DECLARES_METHOD** -> gui.game_control.BrowserController.SequenceIDGenerator.max (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator - **DECLARES_METHOD** -> gui.game_control.BrowserController.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator - **DECLARES_METHOD** -> gui.game_control.BrowserController.SequenceIDGenerator.next (Runtime class dictionary)
- gui.game_control.BrowserController.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.game_control.BrowserController.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.game_control.BrowserController.BROWSER - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.BrowserController - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.BrowserController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.BrowserController.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.init (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.BrowserController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.BrowserController.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.BrowserController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.BrowserController.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.BrowserController.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.BrowserController - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.BrowserController.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.game_control.BrowserController.WebBrowser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onConsoleMessage (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.isReady (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__getBrowserKeyHandler (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onResized (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.sendEvent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.allowMouseWheel (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.browserAction (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.focus (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.ignoreKeyEvents (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.navigateForward (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.hasBrowser (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.setIsAudioMutable (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.skipEscape (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onReadyToShowContent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.navigateBack (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.create (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.browserDown (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.baseUrl (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.isNavigationComplete (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.width (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.browserFocusOut (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onAudioStatusChanged (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onTextureStateChanged (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.updateSize (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.allowRightClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.browserMove (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.onBrowserHide (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.navigateStop (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.initializationUrl (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.height (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.ignoreCtrlClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.allowMiddleClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.refresh (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onCursorUpdated (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.cursor (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadEnd (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.sendMessage (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.isSuccessfulLoad (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.changeTitle (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.handleKeyEvent (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.navigate (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.setAllowAutoLoadingScreen (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onDestroy (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.browserUp (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.onResourceLoadRequest (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.ignoreAltKey (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadingStateChange (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.ready (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.id (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onTitleChange (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.filterNavigation (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.executeJavascript (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.removeFilter (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onJsHostQuery (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onLoadStart (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.destroy (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.ignoreShiftClick (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.onBrowserShow (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.useSpecialKeys (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.isAudioPlaying (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__isValidTitle (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.addFilter (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.url (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.setDisabledKeys (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onChangeAddressBar (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.unfocus (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_PROPERTY** -> gui.game_control.BrowserController.WebBrowser.isFocused (Runtime property descriptor)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser.invalidateView (Runtime class dictionary)
- gui.game_control.BrowserController.WebBrowser - **DECLARES_METHOD** -> gui.game_control.BrowserController.WebBrowser._WebBrowser__onReady (Runtime class dictionary)
- gui.game_control.BrowserController.BrowserEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.BrowserController.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.BrowserController.URLMacros - **DECLARES_METHOD** -> gui.game_control.BrowserController.URLMacros.parse (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros - **DECLARES_METHOD** -> gui.game_control.BrowserController.URLMacros.clear (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros - **DECLARES_METHOD** -> gui.game_control.BrowserController.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros - **DECLARES_METHOD** -> gui.game_control.BrowserController.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.BrowserController.URLMacros - **DECLARES_METHOD** -> gui.game_control.BrowserController.URLMacros._replace (Runtime class dictionary)
- gui.game_control.BrowserController - **IMPORTS** -> Event (Runtime module namespace reference)