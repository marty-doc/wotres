# frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining
- **Objects:** 31
- **Updated:** 2026-12-02 10:59:04

## Objects

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/lobby/epicBattleTraining/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PREBATTLE_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "_EpicBattlePackageBusinessHandler", 
    "absolute_import", 
    "epic_battle_training_room", 
    "epic_battles_list", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "states"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.EVENT_BUS_SCOPE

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler"
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.ViewSettings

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.WindowLayer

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining._EpicBattlePackageBusinessHandler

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

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining - **IMPORTS** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battle_training_room (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining - **IMPORTS** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.epic_battles_list (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getScope (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadView (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.setApp (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.init (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining - **IMPORTS** -> frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.states (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining._EpicBattlePackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.lobby.epicBattleTraining.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)