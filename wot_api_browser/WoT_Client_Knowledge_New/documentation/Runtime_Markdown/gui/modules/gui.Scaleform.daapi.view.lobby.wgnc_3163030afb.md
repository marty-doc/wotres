# gui.Scaleform.daapi.view.lobby.wgnc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.wgnc
- **Objects:** 32
- **Updated:** 2026-12-02 11:02:37

## Objects

### gui.Scaleform.daapi.view.lobby.wgnc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/wgnc/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "LOG_WARNING", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WGNCDialog", 
    "WGNCPollWindow", 
    "WGNC_ALIASES", 
    "WindowLayer", 
    "_WGNCPackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "events", 
    "g_wgncProvider", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.wgnc.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WGNC_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MODAL_BASIC_WINDOW", 
    "NOT_MODAL_BASIC_WINDOW", 
    "POLL_WINDOW", 
    "SWF_DIALOG", 
    "SWF_POLL_WINDOW", 
    "UI_DIALOG", 
    "UI_POLL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCPackageBusinessHandler__showBasicWindow", 
    "_WGNCPackageBusinessHandler__showPollWindow"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showBasicWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showPollWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.wgnc.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.wgnc.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showBasicWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc._WGNCPackageBusinessHandler._WGNCPackageBusinessHandler__showPollWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCDialog (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc.WGNC_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.wgnc.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.wgnc - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.wgnc.WGNCPollWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.wgnc.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.wgnc.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)