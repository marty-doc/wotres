# story_mode.gui.scaleform.daapi.view.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.lobby
- **Objects:** 31
- **Updated:** 2026-12-02 11:23:01

## Objects

### story_mode.gui.scaleform.daapi.view.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleResultsWindow", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "StoryModePackageBusinessHandler", 
    "StoryModeWebViewTransparent", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getSwfExtensionUrl", 
    "getViewSettings", 
    "header", 
    "outro_video"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin", 
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler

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

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModePackageBusinessHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent"
}

### story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent"
}

### story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS"
}

### story_mode.gui.scaleform.daapi.view.lobby.ViewSettings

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

### story_mode.gui.scaleform.daapi.view.lobby.WindowLayer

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

### story_mode.gui.scaleform.daapi.view.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.lobby.getSwfExtensionUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extension, swf)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.scaleform.daapi.view.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- story_mode.gui.scaleform.daapi.view.lobby - **IMPORTS** -> story_mode.gui.scaleform.daapi.view.lobby.outro_video (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModePackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow - **INHERITS** -> story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.BattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby - **IMPORTS** -> story_mode.gui.scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.web_view.WebViewTransparent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._populate (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.StoryModeWebViewTransparent._dispose (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)