# gui.Scaleform.daapi.view.lobby.session_stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.session_stats
- **Objects:** 45
- **Updated:** 2026-12-02 11:01:53

## Objects

### gui.Scaleform.daapi.view.lobby.session_stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ComponentSettings", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "SESSION_STATS_CONSTANTS", 
    "SessionStatsPackageBusinessHandler", 
    "SessionStatsPopover", 
    "SessionStatsSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "session_stats_overview", 
    "session_stats_popover", 
    "session_stats_settings", 
    "session_stats_settings_controller", 
    "session_stats_views", 
    "shared"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.ComponentSettings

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

### gui.Scaleform.daapi.view.lobby.session_stats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SESSION_STATS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "SESSION_BATTLE_STATS_VIEW_LINKAGE", 
    "SESSION_BATTLE_STATS_VIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_PY_ALIAS", 
    "SESSION_STATS_OVERVIEW_VIEW_LINKAGE", 
    "SESSION_STATS_POPOVER", 
    "SESSION_STATS_PROPS_AVERAGE_ASSIST", 
    "SESSION_STATS_PROPS_AVERAGE_DAMAGE", 
    "SESSION_STATS_PROPS_AVERAGE_FRAGS", 
    "SESSION_STATS_PROPS_AVERAGE_VEHICLE_LEVEL", 
    "SESSION_STATS_PROPS_AVERAGE_XP", 
    "SESSION_STATS_PROPS_BLOCKED_DAMAGE", 
    "SESSION_STATS_PROPS_FREE_XP", 
    "SESSION_STATS_PROPS_HELP_DAMAGE", 
    "SESSION_STATS_PROPS_INCOME_CREDITS", 
    "SESSION_STATS_PROPS_INCOME_CRYSTAL", 
    "SESSION_STATS_PROPS_NET_CREDITS", 
    "SESSION_STATS_PROPS_NET_CRYSTAL", 
    "SESSION_STATS_PROPS_RATIO_DAMAGE", 
    "SESSION_STATS_PROPS_RATIO_KILL", 
    "SESSION_STATS_PROPS_SPOTTED", 
    "SESSION_STATS_PROPS_SURVIVED_RATIO", 
    "SESSION_STATS_PROPS_WINS", 
    "SESSION_STATS_PROPS_WIN_RATE", 
    "SESSION_STATS_PROPS_WTR", 
    "SESSION_STATS_PROPS_XP", 
    "SESSION_STATS_SETTINGS_PY_ALIAS", 
    "SESSION_STATS_SETTINGS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_LINKAGE", 
    "SESSION_VEHICLE_STATS_VIEW_PY_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "onShowSettings", 
    "onShowStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SessionStatsSettings__getBattlesBlock", 
    "_SessionStatsSettings__getCommonBlocks", 
    "_SessionStatsSettings__getControlsData", 
    "_SessionStatsSettings__getEconomicsBlock", 
    "_SessionStatsSettings__getHeader", 
    "_SessionStatsSettings__setBattleSettingsStatus", 
    "_SessionStatsSettings__setSettings", 
    "_dispose", 
    "_populate", 
    "onClickApplyBtn", 
    "onClickBackBtn", 
    "onClickResetBtn", 
    "onSettingsInputChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getBattlesBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getCommonBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getControlsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickApplyBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickBackBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickResetBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onSettingsInputChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, identifier, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings"
}

### gui.Scaleform.daapi.view.lobby.session_stats.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.session_stats.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.session_stats.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.session_stats.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.ComponentSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings_controller (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsPopoverMeta.SessionStatsPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover.onShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.shared (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_overview (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.SESSION_STATS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **INHERITS** -> gui.Scaleform.daapi.view.meta.SessionStatsSettingsMeta.SessionStatsSettingsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getEconomicsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickBackBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onSettingsInputChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickResetBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings.onClickApplyBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getCommonBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getBattlesBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__setBattleSettingsStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsSettings._SessionStatsSettings__getControlsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.SessionStatsPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)