# gui.Scaleform.daapi.view.lobby.trainings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings
- **Objects:** 30
- **Updated:** 2026-12-02 11:02:18

## Objects

### gui.Scaleform.daapi.view.lobby.trainings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GroupedViewSettings", 
    "PREBATTLE_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "TrainingRoomBase", 
    "TrainingSettingsWindow", 
    "Trainings", 
    "ViewSettings", 
    "WindowLayer", 
    "_TrainingPackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "formatters", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "sound_constants", 
    "states", 
    "training_room", 
    "trainings_list_base"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings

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

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.getDAAPIObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.replaceSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.toImmutableSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.bringViewToFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layer, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewByCtxEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewBySharedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithDefName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithGenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.setApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler"
}

### gui.Scaleform.daapi.view.lobby.trainings.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.trainings.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.trainings._TrainingPackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.trainings.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.training_room (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings._TrainingPackageBusinessHandler - **INHERITS** -> gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.trainings_list_base (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.Trainings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingSettingsWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.sound_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.states (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.ViewSettings - **INHERITS** -> gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.formatters (Runtime module namespace reference)