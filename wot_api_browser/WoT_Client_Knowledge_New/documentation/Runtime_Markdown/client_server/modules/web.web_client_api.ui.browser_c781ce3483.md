# web.web_client_api.ui.browser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.browser
- **Objects:** 76
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.ui.browser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/browser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "CloseBrowserViewWebApiMixin", 
    "CloseBrowserWindowWebApiMixin", 
    "Field", 
    "IAppLoader", 
    "IBrowserController", 
    "IExternalLinksController", 
    "OpenBrowserOverlayWebApiMixin", 
    "OpenBrowserWindowWebApiMixin", 
    "OpenBuyGoldWebApiMixin", 
    "OpenExternalBrowserWebApiMixin", 
    "POP_UP_CRITERIA", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "W2CSchema", 
    "WebCommandException", 
    "WindowLayer", 
    "_OpenBrowserOverlaySchema", 
    "_OpenBrowserWindowSchema", 
    "_OpenBuyGoldOverlaySchema", 
    "_OpenExternalBrowserSchema", 
    "_tryToCloseWulfView", 
    "absolute_import", 
    "adisp_process", 
    "basestring", 
    "dependency", 
    "getViewName", 
    "long", 
    "showBrowserOverlayView", 
    "showBuyGoldWebOverlay", 
    "w2c", 
    "wulf"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "browser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin.browser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onBrowserClose", 
    "browser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin._onBrowserClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin.browser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader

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

### web.web_client_api.ui.browser.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.browser.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.ui.browser.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openBrowserOverlay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin.openBrowserOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OpenBrowserWindowWebApiMixin__loadBrowser", 
    "_createHandlers", 
    "_onBrowserOpen", 
    "browser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._OpenBrowserWindowWebApiMixin__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._createHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._onBrowserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin.browser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openBuyGoldWebOverlay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin.openBuyGoldWebOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalBrowser"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin.externalBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.POP_UP_CRITERIA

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.URLMacros"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.VIEW_ALIAS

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

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.WebCommandException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.ui.browser.WindowLayer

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

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser._OpenBrowserOverlaySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "blur_bg", 
    "is_client_close_control", 
    "url"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser._OpenBrowserWindowSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "height", 
    "is_modal", 
    "is_solid_border", 
    "show_create_waiting", 
    "show_refresh", 
    "title", 
    "url", 
    "width"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### web.web_client_api.ui.browser._OpenBuyGoldOverlaySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "params"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser._OpenExternalBrowserSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "url"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser._tryToCloseWulfView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (view)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.ui.browser.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.browser.getViewName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewAlias, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.ui.browser.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.browser.long"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.ui.browser.showBuyGoldWebOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.ui.browser.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.ui.browser.WebCommandException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.browser.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.browser._OpenBrowserOverlaySchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.browser.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.Field - **DECLARES_METHOD** -> web.web_client_api.ui.browser.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.browser.Field - **DECLARES_METHOD** -> web.web_client_api.ui.browser.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.load (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.getAllBrowsers (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.removeFilterHandler (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.addFilterHandler (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.getBrowser (Runtime class dictionary)
- web.web_client_api.ui.browser.IBrowserController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IBrowserController.delBrowser (Runtime class dictionary)
- web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenExternalBrowserWebApiMixin.externalBrowser (Runtime class dictionary)
- web.web_client_api.ui.browser.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ui.browser._OpenBuyGoldOverlaySchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._onBrowserOpen (Runtime class dictionary)
- web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._OpenBrowserWindowWebApiMixin__loadBrowser (Runtime class dictionary)
- web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin._createHandlers (Runtime class dictionary)
- web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBrowserWindowWebApiMixin.browser (Runtime class dictionary)
- web.web_client_api.ui.browser.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser._OpenBrowserWindowSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.browser.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.browser.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBrowserOverlayWebApiMixin.openBrowserOverlay (Runtime class dictionary)
- web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.OpenBuyGoldWebApiMixin.openBuyGoldWebOverlay (Runtime class dictionary)
- web.web_client_api.ui.browser.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.long - **DECLARES_METHOD** -> web.web_client_api.ui.browser.long.conjugate (Runtime class dictionary)
- web.web_client_api.ui.browser.long - **DECLARES_METHOD** -> web.web_client_api.ui.browser.long.bit_length (Runtime class dictionary)
- web.web_client_api.ui.browser - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.CloseBrowserViewWebApiMixin.browser (Runtime class dictionary)
- web.web_client_api.ui.browser._OpenExternalBrowserSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.browser - **IMPORTS** -> frameworks.wulf (Runtime module namespace reference)
- web.web_client_api.ui.browser.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.changeSpace (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getWaitingWorker (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.createBattle (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.switchAccountEntity (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.attachCursor (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getAppStateID (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.fini (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.createLobby (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.detachCursor (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.showLobby (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getSpaceID (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.syncCursor (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.destroyLobby (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getDefBattleApp (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.init (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.getApp (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.handleKey (Runtime class dictionary)
- web.web_client_api.ui.browser.IAppLoader - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IAppLoader.destroyBattle (Runtime class dictionary)
- web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin._onBrowserClose (Runtime class dictionary)
- web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin.browser (Runtime class dictionary)
- web.web_client_api.ui.browser.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.browser.URLMacros - **DECLARES_METHOD** -> web.web_client_api.ui.browser.URLMacros.parse (Runtime class dictionary)
- web.web_client_api.ui.browser.URLMacros - **DECLARES_METHOD** -> web.web_client_api.ui.browser.URLMacros.clear (Runtime class dictionary)
- web.web_client_api.ui.browser.URLMacros - **DECLARES_METHOD** -> web.web_client_api.ui.browser.URLMacros._getUserMacrosName (Runtime class dictionary)
- web.web_client_api.ui.browser.URLMacros - **DECLARES_METHOD** -> web.web_client_api.ui.browser.URLMacros.hasMarcos (Runtime class dictionary)
- web.web_client_api.ui.browser.URLMacros - **DECLARES_METHOD** -> web.web_client_api.ui.browser.URLMacros._replace (Runtime class dictionary)
- web.web_client_api.ui.browser.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.browser.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IExternalLinksController.getURL (Runtime class dictionary)
- web.web_client_api.ui.browser.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IExternalLinksController.externalAllowed (Runtime class dictionary)
- web.web_client_api.ui.browser.IExternalLinksController - **DECLARES_METHOD** -> web.web_client_api.ui.browser.IExternalLinksController.open (Runtime class dictionary)