# gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip
- **Objects:** 40
- **Updated:** 2026-12-02 11:13:38

## Objects

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tanksetup/tooltips/popular_loadouts_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IItemsCache", 
    "PopularLoadoutsTooltip", 
    "PopularLoadoutsTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "fillVehicleModel", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PopularLoadoutsTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_optionalDevicesResultType", 
    "_vehCompDescr", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getOptionalDevicesResultType", 
    "setOptionalDevicesResultType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel.getOptionalDevicesResultType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel"
}

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel.setOptionalDevicesResultType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel"
}

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, Vehicles

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

## Relationships

- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.vehicle_model.VehicleModel (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel.setOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel.getOptionalDevicesResultType (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.PopularLoadoutsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tanksetup.tooltips.popular_loadouts_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)