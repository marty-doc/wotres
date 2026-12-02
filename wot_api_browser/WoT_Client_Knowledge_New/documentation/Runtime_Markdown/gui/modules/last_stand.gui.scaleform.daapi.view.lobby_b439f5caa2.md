# last_stand.gui.scaleform.daapi.view.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.lobby
- **Objects:** 38
- **Updated:** 2026-12-02 11:21:26

## Objects

### last_stand.gui.scaleform.daapi.view.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BattleResultWindow", 
    "EVENT_BUS_SCOPE", 
    "ExtensionBrowser", 
    "GroupedViewSettings", 
    "HangarWindow", 
    "LAST_STAND_HANGAR_ALIASES", 
    "LS_CM_HANDLER_TYPE", 
    "LobbyPackageBusinessHandler", 
    "PackageBusinessHandler", 
    "RewardPathWindow", 
    "ScopeTemplates", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar", 
    "header", 
    "ls_user_cm_handlers", 
    "store", 
    "tank_setup", 
    "vehicle_preview"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.BattleResultWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings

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

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings"
}

### last_stand.gui.scaleform.daapi.view.lobby.HangarWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LAST_STAND_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LS_BROWSER", 
    "LS_ENTRY_POINT", 
    "LS_HANGAR", 
    "LS_HERO_PREVIEW", 
    "LS_MODULE_INFO", 
    "LS_REWARD_PATH", 
    "LS_VEHICLE_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LS_CM_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LobbyPackageBusinessHandler__moduleWindowHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler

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

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### last_stand.gui.scaleform.daapi.view.lobby.RewardPathWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LAST_STAND_BATTLE_PAGE", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS"
}

### last_stand.gui.scaleform.daapi.view.lobby.ViewSettings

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

### last_stand.gui.scaleform.daapi.view.lobby.WindowLayer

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

### last_stand.gui.scaleform.daapi.view.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.LS_CM_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.HangarWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.ExtensionBrowser._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.VIEW_ALIAS._const_type (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.BattleResultWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.store (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.LAST_STAND_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.RewardPathWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.ls_user_cm_handlers (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby - **IMPORTS** -> last_stand.gui.scaleform.daapi.view.lobby.vehicle_preview (Runtime module namespace reference)