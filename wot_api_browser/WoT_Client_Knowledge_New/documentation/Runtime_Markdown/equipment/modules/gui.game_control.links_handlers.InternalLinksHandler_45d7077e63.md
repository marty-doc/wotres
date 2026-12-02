# gui.game_control.links_handlers.InternalLinksHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.links_handlers.InternalLinksHandler
- **Objects:** 26
- **Updated:** 2026-12-02 11:05:22

## Objects

### gui.game_control.links_handlers.InternalLinksHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/links_handlers/InternalLinksHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IBrowserController", 
    "IInternalLinksController", 
    "InternalLinksHandler", 
    "LOG_ERROR", 
    "URLMacros", 
    "_LISTENERS", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "iteritems"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.GUI_SETTINGS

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

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IBrowserController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getURL"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_InternalLinksHandler__openInternalBrowse", 
    "browserCtrl", 
    "fini", 
    "getURL", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.game_control.IInternalLinksController"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler._InternalLinksHandler__openInternalBrowse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.links_handlers.InternalLinksHandler.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.links_handlers.InternalLinksHandler.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.game_control.links_handlers.InternalLinksHandler.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IInternalLinksController.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.game_control.links_handlers.InternalLinksHandler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.load (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.IBrowserController - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler - **INHERITS** -> skeletons.gui.game_control.IInternalLinksController (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.fini (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler._InternalLinksHandler__openInternalBrowse (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.getURL (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.InternalLinksHandler.init (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.URLMacros.parse (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.URLMacros.clear (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.links_handlers.InternalLinksHandler.URLMacros - **DECLARES_METHOD** -> gui.game_control.links_handlers.InternalLinksHandler.URLMacros._replace (Runtime class dictionary)