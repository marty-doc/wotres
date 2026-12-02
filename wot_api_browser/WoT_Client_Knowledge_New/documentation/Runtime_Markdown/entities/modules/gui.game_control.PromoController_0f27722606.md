# gui.game_control.PromoController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.PromoController
- **Objects:** 299
- **Updated:** 2026-12-02 11:05:09

## Objects

### gui.game_control.PromoController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/PromoController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "BattlePassWebApi", 
    "BigWorld", 
    "BlueprintsConvertSaleWebApi", 
    "BrowserEvent", 
    "BrowserView", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventManager", 
    "GUI_SETTINGS", 
    "GuiImplViewLoadParams", 
    "IBrowserController", 
    "IEventsNotificationsController", 
    "IGuiLoader", 
    "ILobbyContext", 
    "ILoginManager", 
    "IPromoController", 
    "IPromoLogger", 
    "ISettingsCore", 
    "IWebController", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "PlatformWebApi", 
    "PromoController", 
    "PromoGetTeaserRequestCtx", 
    "PromoGetUnreadCountRequestCtx", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "PromoLogSubjectType", 
    "PromoSendTeaserShownRequestCtx", 
    "PromoWebApi", 
    "R", 
    "RankedBattlesWebApi", 
    "RequestWebApi", 
    "ScopeTemplates", 
    "ShopWebApi", 
    "SocialWebApi", 
    "URLMacros", 
    "VehiclesWebApi", 
    "_PromoData", 
    "_logger", 
    "_showBrowserView", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "gc_constants", 
    "isPlayerAccount", 
    "isPopupsWindowsOpenDisabled", 
    "logging", 
    "makeSettings", 
    "namedtuple", 
    "sf_lobby", 
    "showHangar", 
    "sound_web_api", 
    "typing", 
    "ui_web_api", 
    "url_formatters", 
    "webApiCollection"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BattlePassWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassWebApi__battlePass", 
    "_BattlePassWebApi__getTankmenScreenID", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "finishBattlePassPurchase", 
    "getHandlers", 
    "handleGetInfo", 
    "handleShowView", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.PromoController.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.PromoController.BattlePassWebApi.finishBattlePassPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.PromoController.BattlePassWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.BattlePassWebApi.handleGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.PromoController.BattlePassWebApi.handleShowView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BattlePassWebApi"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "doExchangeBlueprints", 
    "getBlueprintBalance", 
    "getBlueprintExchangeCategories", 
    "getBlueprintOfferByCategory", 
    "getExchangeEndTime", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.doExchangeBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getExchangeEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.BrowserEvent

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

### gui.game_control.PromoController.BrowserView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_BrowserView__appLoader", 
    "_BrowserView__closedByUser", 
    "_BrowserView__forceClosed", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__onBrowserObtained", 
    "_BrowserView__onClose", 
    "_BrowserView__savedBackAlpha", 
    "_BrowserView__settings", 
    "_BrowserView__setupBrowser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "onCloseView"
  ], 
  "bases": [
    "gui.impl.common.browser.Browser"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._BrowserView__initSoundSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, soundSpaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._BrowserView__onBrowserObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._BrowserView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._BrowserView__setupBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.BrowserView.onCloseView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.BrowserView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.EVENT_BUS_SCOPE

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

### gui.game_control.PromoController.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.PromoController.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.GUI_SETTINGS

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

### gui.game_control.PromoController.GuiImplViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.GuiImplViewLoadParams.scope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.GuiImplViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.GuiImplViewLoadParams.viewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.GuiImplViewLoadParams"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.IBrowserController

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

### gui.game_control.PromoController.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IEventsNotificationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventsNotifications", 
    "onEventNotificationsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.PromoController.IEventsNotificationsController.getEventsNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IEventsNotificationsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.PromoController.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.PromoController.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.PromoController.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Platform and System Integration

### gui.game_control.PromoController.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.PromoController.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.game_control.PromoController.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.PromoController.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.PromoController.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IPromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.PromoController.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.PromoController.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.PromoController.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IPromoLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.PromoController.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.PromoController.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.PromoController.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.IWebController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PlatformWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_PlatformWebApi__getApi", 
    "_PlatformWebApi__loginManager", 
    "_PlatformWebApi__mapping", 
    "getHandlers", 
    "getType", 
    "isConnected", 
    "isInited", 
    "isOverlayEnabled", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi._PlatformWebApi__getApi

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PlatformWebApi.isOverlayEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PlatformWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_PromoController__addAuthParams", 
    "_PromoController__addSteamParams", 
    "_PromoController__browserCtrl", 
    "_PromoController__clearWatcher", 
    "_PromoController__handleBrowserCreated", 
    "_PromoController__lobbyContext", 
    "_PromoController__logger", 
    "_PromoController__loginManager", 
    "_PromoController__needToGetTeasersInfo", 
    "_PromoController__notificationsCtrl", 
    "_PromoController__onEventNotification", 
    "_PromoController__onPromoClosed", 
    "_PromoController__onTeaserClosed", 
    "_PromoController__onTeaserShown", 
    "_PromoController__processPromo", 
    "_PromoController__registerAndShowPromoBrowser", 
    "_PromoController__registerLoadingCallback", 
    "_PromoController__requestPromoCount", 
    "_PromoController__settingsCore", 
    "_PromoController__showBrowserView", 
    "_PromoController__showTeaser", 
    "_PromoController__stop", 
    "_PromoController__tryToShowTeaser", 
    "_PromoController__updatePromoCount", 
    "_PromoController__updateTeaserData", 
    "_PromoController__updateWebBrgData", 
    "_PromoController__webController", 
    "app", 
    "checkIntervalInBattles", 
    "fini", 
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IPromoController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__addAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.PromoController.PromoController._PromoController__addSteamParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__clearWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__handleBrowserCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__needToGetTeasersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__onEventNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, added, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.PromoController.PromoController._PromoController__onPromoClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__onTeaserClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__onTeaserShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__processPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, promos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.PromoController._PromoController__registerAndShowPromoBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, closeCallback, loadingCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__registerLoadingCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.PromoController._PromoController__requestPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoController._PromoController__showBrowserView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.PromoController._PromoController__showTeaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__tryToShowTeaser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__updatePromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__updateTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController._PromoController__updateWebBrgData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.checkIntervalInBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### gui.game_control.PromoController.PromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.PromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.PromoGetTeaserRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAdditionalData", 
    "getDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetTeaserRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoGetTeaserRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCount", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoGetUnreadCountRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoGetUnreadCountRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoLogSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoLogSubjectType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "INDEX", 
    "PROMO_SCREEN", 
    "PROMO_SCREEN_OR_INDEX", 
    "TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getPromoID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getPromoID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoSendTeaserShownRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoSendTeaserShownRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.PromoWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_promoCtrl", 
    "getHandlers", 
    "promoCount", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.PromoWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.PromoWebApi.promoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.PromoWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.PromoController.RankedBattlesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RankedBattlesWebApi__eventsCache", 
    "_RankedBattlesWebApi__getRankedSeasonDossier", 
    "_RankedBattlesWebApi__itemsCache", 
    "_RankedBattlesWebApi__rankedController", 
    "closeBrowser", 
    "getGamemodeState", 
    "getHandlers", 
    "getPlatformQuestsInfo", 
    "getSeasonsStats", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.ranked.OpenRankedPagesMixin"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.PromoController.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonKey, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.PromoController.RankedBattlesWebApi.closeBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.PromoController.RankedBattlesWebApi.getGamemodeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.game_control.PromoController.RankedBattlesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.game_control.PromoController.RankedBattlesWebApi.getPlatformQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.PromoController.RankedBattlesWebApi.getSeasonsStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RankedBattlesWebApi"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.PromoController.RequestWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.PromoController.RequestWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.RequestWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController.ShopWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.shop.actions.ActionsWebApiMixin", 
    "web.web_client_api.shop.stats.BalanceWebApiMixin", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin", 
    "web.web_client_api.shop.trade.TradeWebApiMixin", 
    "web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin", 
    "web.web_client_api.shop.boosters.BoostersInfoWebApiMixin", 
    "web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin", 
    "web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin", 
    "web.web_client_api.shop.common.SettingsWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.game_control.PromoController.ShopWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.ShopWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.PromoController.SocialWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "friendsStatus", 
    "getHandlers", 
    "getPlayerInfo", 
    "isPlayerOnline", 
    "lobbyContext", 
    "usersStorage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.PromoController.SocialWebApi.friendsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.SocialWebApi"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.SocialWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.game_control.PromoController.SocialWebApi.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.PromoController.SocialWebApi.isPlayerOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.SocialWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.PromoController.URLMacros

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

### gui.game_control.PromoController.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.URLMacros"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.VehiclesWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehiclesWebApi__getAvgDamageShells", 
    "_VehiclesWebApi__getPiercingPowerShells", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "dismountVehicleEnhancement", 
    "getHandlers", 
    "itemsCache", 
    "setVehicleEnhancement", 
    "vehicleInfo", 
    "vehicleParams", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema", 
    "web.web_client_api.shop.stock.ItemsWebApiMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, User Interface

### gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.game_control.PromoController.VehiclesWebApi.dismountVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.PromoController.VehiclesWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.PromoController.VehiclesWebApi.setVehicleEnhancement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.PromoController.VehiclesWebApi.vehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.game_control.PromoController.VehiclesWebApi.vehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController.VehiclesWebApi"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.PromoController._PromoData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PromoData(url, closeCallback, source)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "closeCallback", 
    "source", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController._PromoData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController._PromoData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PromoData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController._PromoData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PromoData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController._PromoData.closeCallback

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.PromoController._PromoData.source

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController._PromoData.url

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.PromoController._PromoData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController._logger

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

### gui.game_control.PromoController._showBrowserView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.PromoController.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.PromoController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.PromoController.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.isPopupsWindowsOpenDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.game_control.PromoController.makeSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.PromoController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.PromoController.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.PromoController.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_control.PromoController.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.init (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.PromoController.ILoginManager - **DECLARES_METHOD** -> gui.game_control.PromoController.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> helpers.http.url_formatters (Runtime module namespace reference)
- gui.game_control.PromoController.PromoLogSourceType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.PromoController - **INHERITS** -> skeletons.gui.game_control.IPromoController (Runtime class __bases__)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__addAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__updateTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__updateWebBrgData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_PROPERTY** -> gui.game_control.PromoController.PromoController.app (Runtime property descriptor)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__needToGetTeasersInfo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.subscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.fini (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__addSteamParams (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.unsubscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__registerAndShowPromoBrowser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__showBrowserView (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__tryToShowTeaser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__stop (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__requestPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.showFieldPost (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__registerLoadingCallback (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.showPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.setNewTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__updatePromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_PROPERTY** -> gui.game_control.PromoController.PromoController.isPromoOpen (Runtime property descriptor)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__processPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__clearWatcher (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__onPromoClosed (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.isTeaserOpen (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.onDisconnected (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__onTeaserClosed (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.onLobbyInited (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.isActive (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__showTeaser (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController.getPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_PROPERTY** -> gui.game_control.PromoController.PromoController.checkIntervalInBattles (Runtime property descriptor)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__handleBrowserCreated (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__onTeaserShown (Runtime class dictionary)
- gui.game_control.PromoController.PromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoController._PromoController__onEventNotification (Runtime class dictionary)
- gui.game_control.PromoController.PromoLogActions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.BrowserView - **INHERITS** -> gui.impl.common.browser.Browser (Runtime class __bases__)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._BrowserView__onClose (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._finalize (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._onLoading (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._initialize (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._BrowserView__onBrowserObtained (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView._BrowserView__setupBrowser (Runtime class dictionary)
- gui.game_control.PromoController.BrowserView - **DECLARES_METHOD** -> gui.game_control.PromoController.BrowserView.onCloseView (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.SocialWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.SocialWebApi.getPlayerInfo (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.SocialWebApi.isPlayerOnline (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.SocialWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.SocialWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.SocialWebApi.friendsStatus (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.game_control.PromoController.VehiclesWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getAvgDamageShells (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi._VehiclesWebApi__getPiercingPowerShells (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi.dismountVehicleEnhancement (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi.vehicleParams (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi.setVehicleEnhancement (Runtime class dictionary)
- gui.game_control.PromoController.VehiclesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.VehiclesWebApi.vehicleInfo (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.load (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.PromoController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.PromoController.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetUnreadCountRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoGetUnreadCountRequestCtx.getCount (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.PromoController - **IMPORTS** -> web.web_client_api.sound (Runtime module namespace reference)
- gui.game_control.PromoController.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.IPromoLogger - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoLogger.fini (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoLogger.logAction (Runtime class dictionary)
- gui.game_control.PromoController.IPromoLogger - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **INHERITS** -> web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.RequestWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.doExchangeBlueprints (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getExchangeEndTime (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory (Runtime class dictionary)
- gui.game_control.PromoController.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BlueprintsConvertSaleWebApi.getBlueprintBalance (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.PromoController - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.PromoController._PromoData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.PromoController._PromoData - **DECLARES_METHOD** -> gui.game_control.PromoController._PromoData._replace (Runtime class dictionary)
- gui.game_control.PromoController._PromoData - **DECLARES_METHOD** -> gui.game_control.PromoController._PromoData._make (Runtime class dictionary)
- gui.game_control.PromoController._PromoData - **DECLARES_PROPERTY** -> gui.game_control.PromoController._PromoData.source (Runtime property descriptor)
- gui.game_control.PromoController._PromoData - **DECLARES_METHOD** -> gui.game_control.PromoController._PromoData._asdict (Runtime class dictionary)
- gui.game_control.PromoController._PromoData - **DECLARES_PROPERTY** -> gui.game_control.PromoController._PromoData.url (Runtime property descriptor)
- gui.game_control.PromoController._PromoData - **DECLARES_PROPERTY** -> gui.game_control.PromoController._PromoData.closeCallback (Runtime property descriptor)
- gui.game_control.PromoController.BrowserEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.PromoController.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.URLMacros - **DECLARES_METHOD** -> gui.game_control.PromoController.URLMacros.parse (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros - **DECLARES_METHOD** -> gui.game_control.PromoController.URLMacros.clear (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros - **DECLARES_METHOD** -> gui.game_control.PromoController.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros - **DECLARES_METHOD** -> gui.game_control.PromoController.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.PromoController.URLMacros - **DECLARES_METHOD** -> gui.game_control.PromoController.URLMacros._replace (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi.isInited (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi._PlatformWebApi__getApi (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi.getType (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi.isConnected (Runtime class dictionary)
- gui.game_control.PromoController.PlatformWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PlatformWebApi.isOverlayEnabled (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.addListener (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.stop (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.fini (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.login (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.start (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.init (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.changeState (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.PromoController.IWebController - **DECLARES_METHOD** -> gui.game_control.PromoController.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- gui.game_control.PromoController.BattlePassWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BattlePassWebApi.finishBattlePassPurchase (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BattlePassWebApi.handleGetInfo (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BattlePassWebApi.handleShowView (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BattlePassWebApi._BattlePassWebApi__getTankmenScreenID (Runtime class dictionary)
- gui.game_control.PromoController.BattlePassWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.BattlePassWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.actions.ActionsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stats.BalanceWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.stock.ItemsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.trade.TradeWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.unified_trade_in.UnifiedTradeInWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.boosters.BoostersInfoWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.renewable_subscription.RenewableSubWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.telecom_rentals.TelecomRentalsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **INHERITS** -> web.web_client_api.shop.common.SettingsWebApiMixin (Runtime class __bases__)
- gui.game_control.PromoController.ShopWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.ShopWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.GuiImplViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.PromoController.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.PromoController.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.game_control.PromoController.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.PromoController.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.PromoController.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.PromoController.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.game_control.PromoController.PromoLogSubjectType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoGetTeaserRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoGetTeaserRequestCtx.getAdditionalData (Runtime class dictionary)
- gui.game_control.PromoController.PromoGetTeaserRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoGetTeaserRequestCtx.getDataObj (Runtime class dictionary)
- gui.game_control.PromoController.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.PromoController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.PromoController.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.PromoController.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.PromoController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.PromoController.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.PromoController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.PromoController.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **INHERITS** -> web.web_client_api.ui.ranked.OpenRankedPagesMixin (Runtime class __bases__)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi.getGamemodeState (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi.getPlatformQuestsInfo (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi.getSeasonsStats (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi.closeBrowser (Runtime class dictionary)
- gui.game_control.PromoController.RankedBattlesWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.RankedBattlesWebApi._RankedBattlesWebApi__getRankedSeasonDossier (Runtime class dictionary)
- gui.game_control.PromoController.IEventsNotificationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IEventsNotificationsController - **DECLARES_METHOD** -> gui.game_control.PromoController.IEventsNotificationsController.getEventsNotifications (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.showPromo (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.isActive (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.getPromoCount (Runtime class dictionary)
- gui.game_control.PromoController.IPromoController - **DECLARES_METHOD** -> gui.game_control.PromoController.IPromoController.showFieldPost (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.PromoController - **IMPORTS** -> gui.game_control.gc_constants (Runtime module namespace reference)
- gui.game_control.PromoController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.PromoController.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.EventManager - **DECLARES_PROPERTY** -> gui.game_control.PromoController.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.PromoController.EventManager - **DECLARES_METHOD** -> gui.game_control.PromoController.EventManager.clear (Runtime class dictionary)
- gui.game_control.PromoController.EventManager - **DECLARES_METHOD** -> gui.game_control.PromoController.EventManager.register (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.game_control.PromoController.PromoWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.PromoWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoWebApi.promoCount (Runtime class dictionary)
- gui.game_control.PromoController.PromoWebApi - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoWebApi.getHandlers (Runtime class dictionary)
- gui.game_control.PromoController - **IMPORTS** -> web.web_client_api.ui (Runtime module namespace reference)
- gui.game_control.PromoController.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.PromoController.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.PromoController.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.PromoController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.PromoController.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx - **INHERITS** -> gui.wgcg.promo_screens.contexts.BasePromoTeaserRequestCtx (Runtime class __bases__)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getPromoID (Runtime class dictionary)
- gui.game_control.PromoController.PromoSendTeaserShownRequestCtx - **DECLARES_METHOD** -> gui.game_control.PromoController.PromoSendTeaserShownRequestCtx.getRequestType (Runtime class dictionary)
- gui.game_control.PromoController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.PromoController.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.PromoController.Event - **DECLARES_METHOD** -> gui.game_control.PromoController.Event.clear (Runtime class dictionary)