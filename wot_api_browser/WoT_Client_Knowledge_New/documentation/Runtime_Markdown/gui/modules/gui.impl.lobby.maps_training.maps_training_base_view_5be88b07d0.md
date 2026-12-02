# gui.impl.lobby.maps_training.maps_training_base_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.maps_training.maps_training_base_view
- **Objects:** 56
- **Updated:** 2026-12-02 11:12:34

## Objects

### gui.impl.lobby.maps_training.maps_training_base_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_training/maps_training_base_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "IAppLoader", 
    "MapsTrainingBaseView", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_base_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Entities and Components

### gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BACKGROUND_ALPHA", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "_onMouseOver3dScene", 
    "_onMoveSpace", 
    "_removeListeners", 
    "appLoader", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView.viewModel (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._initialize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.MapsTrainingBaseView._addListeners (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.maps_training.maps_training_base_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.maps_training.maps_training_base_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)