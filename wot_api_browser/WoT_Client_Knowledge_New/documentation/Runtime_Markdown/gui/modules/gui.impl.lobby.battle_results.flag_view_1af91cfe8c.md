# gui.impl.lobby.battle_results.flag_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.flag_view
- **Objects:** 61
- **Updated:** 2026-12-02 11:10:49

## Objects

### gui.impl.lobby.battle_results.flag_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/flag_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FlagView", 
    "FlagViewModel", 
    "FlagWindow", 
    "IRoutableView", 
    "R", 
    "SubstateRouter", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "_TEXTURE_PATH", 
    "getLobbyStateMachine"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_VIEW_SETTINGS_LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getLsmStateClass", 
    "_onLoading", 
    "getRouterModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView._getLsmStateClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getRouterType", 
    "getWinStatus", 
    "router", 
    "setAchievements", 
    "setWinStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.getWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.flag_view.FlagViewModel.setWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.FlagViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.FlagWindow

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

### gui.impl.lobby.battle_results.flag_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.flag_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

### gui.impl.lobby.battle_results.flag_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.flag_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.battle_results.flag_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.flag_view.WindowImpl"
}

### gui.impl.lobby.battle_results.flag_view._TEXTURE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

particles/content_deferred/GFX_models/environment/hangar_v4/screen_flag.dds

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Localization and Text

### gui.impl.lobby.battle_results.flag_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_results.flag_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.SubstateRouter.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.SubstateRouter.onEnterState (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.SubstateRouter.isObservingState (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.SubstateRouter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.SubstateRouter.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.FlagView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagView._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagView._getLsmStateClass (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.getWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.FlagViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.FlagViewModel.setWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.flag_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.flag_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.flag_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)