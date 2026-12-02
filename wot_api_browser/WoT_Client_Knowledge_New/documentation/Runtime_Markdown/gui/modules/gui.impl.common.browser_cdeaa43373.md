# gui.impl.common.browser

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.browser
- **Objects:** 86
- **Updated:** 2026-12-02 11:06:10

## Objects

### gui.impl.common.browser

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/browser.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Browser", 
    "BrowserModel", 
    "BrowserSettings", 
    "BrowserState", 
    "BrowserViewWebHandlers", 
    "Event", 
    "IBrowserController", 
    "PageState", 
    "R", 
    "TViewModel", 
    "TetxureState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_Browser__backUrl", 
    "_Browser__browser", 
    "_Browser__browserCtrl", 
    "_Browser__browserId", 
    "_Browser__eventManager", 
    "_Browser__initBrowser", 
    "_Browser__loadBrowser", 
    "_Browser__onBrowserAddedHandler", 
    "_Browser__onCreateVebView", 
    "_Browser__onFocus", 
    "_Browser__onJsHostQuery", 
    "_Browser__onLoadEnd", 
    "_Browser__onLoadStart", 
    "_Browser__onLoadingStateChange", 
    "_Browser__onReload", 
    "_Browser__onTextureStateChanged", 
    "_Browser__onTitleChange", 
    "_Browser__onUnfocus", 
    "_Browser__url", 
    "_Browser__webCommandHandler", 
    "_Browser__webHandlersMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "backUrl", 
    "browser", 
    "onBrowserObtained", 
    "setBackUrl", 
    "setWaitingMessage", 
    "showLoading", 
    "url"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__initBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__loadBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onBrowserAddedHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.Browser._Browser__onCreateVebView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onJsHostQuery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onLoadEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onLoadStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onLoadingStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLoading, allowAutoLoadingScreenChange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onTextureStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOk)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Graphics and Rendering

### gui.impl.common.browser.Browser._Browser__onTitleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._Browser__onUnfocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.Browser.backUrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser.browser

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser.setBackUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser.setWaitingMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser.showLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.Browser.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.Browser"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.BrowserModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "createWebView", 
    "focus", 
    "getBrowserState", 
    "getHttpStatusCode", 
    "getId", 
    "getPageState", 
    "getTexState", 
    "getTitle", 
    "getWaitingMessage", 
    "reload", 
    "setBrowserState", 
    "setHttpStatusCode", 
    "setId", 
    "setPageState", 
    "setTexState", 
    "setTitle", 
    "setWaitingMessage", 
    "unfocus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getBrowserState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getHttpStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getPageState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getTexState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.getWaitingMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setBrowserState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setHttpStatusCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setPageState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setTexState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserModel.setWaitingMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.BrowserSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "frameworks.wulf.view.view.ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.BrowserState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FORCELOADING", 
    "INITIALIZATION", 
    "LOADED", 
    "LOADING", 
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

### gui.impl.common.browser.BrowserState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.BrowserViewWebHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BrowserViewWebHandlers__browser", 
    "_BrowserViewWebHandlers__onWebCommandCallback", 
    "_BrowserViewWebHandlers__onWebEventCallback", 
    "_BrowserViewWebHandlers__webCommandHandler", 
    "_BrowserViewWebHandlers__webEventSender", 
    "fini", 
    "handleCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables

### gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbackData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Events and Handlers

### gui.impl.common.browser.BrowserViewWebHandlers.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.BrowserViewWebHandlers.handleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.BrowserViewWebHandlers"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.IBrowserController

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

### gui.impl.common.browser.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.browser.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.browser.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.browser.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.browser.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.IBrowserController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.common.browser.PageState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "INITIALIZATION", 
    "LOADED", 
    "LOADING", 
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

### gui.impl.common.browser.PageState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.PageState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.common.browser.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.browser.TetxureState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FAILED", 
    "INITIALIZATION", 
    "LOADED", 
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

### gui.impl.common.browser.TetxureState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.TetxureState"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

### gui.impl.common.browser.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.browser.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.browser.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.browser.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.browser.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.browser._logger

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

### gui.impl.common.browser.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.common.browser.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.common.browser.ViewFlags - **DECLARES_METHOD** -> gui.impl.common.browser.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.common.browser.PageState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.PageState - **DECLARES_METHOD** -> gui.impl.common.browser.PageState._member_type_ (Runtime class dictionary)
- gui.impl.common.browser - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.browser.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.load (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.getBrowser (Runtime class dictionary)
- gui.impl.common.browser.IBrowserController - **DECLARES_METHOD** -> gui.impl.common.browser.IBrowserController.delBrowser (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getTexState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setPageState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setTitle (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getPageState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setTexState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getTitle (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setHttpStatusCode (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel._initialize (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getId (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setBrowserState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getHttpStatusCode (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.setId (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getBrowserState (Runtime class dictionary)
- gui.impl.common.browser.BrowserModel - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserModel.getWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.Browser - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onTitleChange (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser.showLoading (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._finalize (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onReload (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__initBrowser (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onLoadEnd (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onJsHostQuery (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser.setBackUrl (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._getEvents (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onBrowserAddedHandler (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onUnfocus (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_PROPERTY** -> gui.impl.common.browser.Browser.backUrl (Runtime property descriptor)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__loadBrowser (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onLoadingStateChange (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onTextureStateChanged (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_PROPERTY** -> gui.impl.common.browser.Browser.url (Runtime property descriptor)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser.setWaitingMessage (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onLoadStart (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onFocus (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_METHOD** -> gui.impl.common.browser.Browser._Browser__onCreateVebView (Runtime class dictionary)
- gui.impl.common.browser.Browser - **DECLARES_PROPERTY** -> gui.impl.common.browser.Browser.browser (Runtime property descriptor)
- gui.impl.common.browser.TetxureState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.TetxureState - **DECLARES_METHOD** -> gui.impl.common.browser.TetxureState._member_type_ (Runtime class dictionary)
- gui.impl.common.browser - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.common.browser - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.common.browser.BrowserSettings - **INHERITS** -> frameworks.wulf.view.view.ViewSettings (Runtime class __bases__)
- gui.impl.common.browser.BrowserState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.common.browser.BrowserState - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserState._member_type_ (Runtime class dictionary)
- gui.impl.common.browser - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.common.browser.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.browser.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.browser.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.browser.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings - **DECLARES_METHOD** -> gui.impl.common.browser.ViewSettings.clear (Runtime class dictionary)
- gui.impl.common.browser.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.browser.ViewSettings.flags (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.browser.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.common.browser.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.browser.ViewSettings.model (Runtime property descriptor)
- gui.impl.common.browser.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.common.browser.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.browser.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserViewWebHandlers.fini (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserViewWebHandlers.handleCommand (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebEventCallback (Runtime class dictionary)
- gui.impl.common.browser.BrowserViewWebHandlers - **DECLARES_METHOD** -> gui.impl.common.browser.BrowserViewWebHandlers._BrowserViewWebHandlers__onWebCommandCallback (Runtime class dictionary)
- gui.impl.common.browser - **IMPORTS** -> Event (Runtime module namespace reference)