# gui.Scaleform.daapi.view.login.RssNewsFeed

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.RssNewsFeed
- **Objects:** 36
- **Updated:** 2026-12-02 11:02:40

## Objects

### gui.Scaleform.daapi.view.login.RssNewsFeed

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/RssNewsFeed.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "GUI_SETTINGS", 
    "IBrowserController", 
    "IExternalLinksController", 
    "ResMgr", 
    "RssNewsFeed", 
    "RssNewsFeedMeta", 
    "URLMacros", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "uuid"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DESCRIPTION_CUT_LENGTH", 
    "DESCRIPTION_MAX_LENGTH", 
    "DESCRIPTION_TAIL", 
    "SHOW_NEWS_COUNT", 
    "UPDATE_INTERVAL", 
    "_RssNewsFeed__clearCallback", 
    "_RssNewsFeed__getRssUrl", 
    "_RssNewsFeed__onRssFeedReceived", 
    "_RssNewsFeed__prepareData", 
    "_RssNewsFeed__requestFeed", 
    "_RssNewsFeed__updateCallback", 
    "_dispose", 
    "_populate", 
    "externalBrowser", 
    "getFeed", 
    "internalBrowser", 
    "openBrowser"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RssNewsFeedMeta.RssNewsFeedMeta"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__getRssUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__onRssFeedReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__prepareData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__requestFeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__updateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.getFeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.openBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkToOpen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateFeedS", 
    "openBrowser"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.as_updateFeedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.openBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkToOpen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros"
}

### gui.Scaleform.daapi.view.login.RssNewsFeed._logger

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

### gui.Scaleform.daapi.view.login.RssNewsFeed.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.RssNewsFeed.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.parse (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros.hasMarcos (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.URLMacros._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **IMPORTS** -> uuid (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.openBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeedMeta.as_updateFeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IBrowserController.delBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **INHERITS** -> gui.Scaleform.daapi.view.meta.RssNewsFeedMeta.RssNewsFeedMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__getRssUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.getFeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__prepareData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__onRssFeedReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__updateCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed._RssNewsFeed__requestFeed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.RssNewsFeed.openBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.RssNewsFeed - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.getURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.RssNewsFeed.IExternalLinksController.open (Runtime class dictionary)