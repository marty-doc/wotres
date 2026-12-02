# comp7_core.gui.impl.lobby.no_vehicles_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.no_vehicles_screen
- **Objects:** 55
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.gui.impl.lobby.no_vehicles_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/no_vehicles_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "IGlobalListener", 
    "NoVehiclesScreen", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "showHangar"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.BackportTooltipWindow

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_NoVehiclesScreen__addListeners", 
    "_NoVehiclesScreen__onClose", 
    "_NoVehiclesScreen__onModeConfigChanged", 
    "_NoVehiclesScreen__onPollServerTime", 
    "_NoVehiclesScreen__onStatusUpdated", 
    "_NoVehiclesScreen__removeListeners", 
    "_NoVehiclesScreen__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_finalize", 
    "_getEvents", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._errorReasonClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings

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

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.no_vehicles_screen.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.no_vehicles_screen.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- comp7_core.gui.impl.lobby.no_vehicles_screen.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewFlags.getViewType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen - **IMPORTS** -> comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.flags (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewSettings.model (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__removeListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__addListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onPollServerTime (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__updateData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onStatusUpdated (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onClose (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._getEvents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen._NoVehiclesScreen__onModeConfigChanged (Runtime class dictionary)