# holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip
- **Objects:** 47
- **Updated:** 2026-12-02 11:19:34

## Objects

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_resource_collector_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HoResourceCollectorTooltipModel", 
    "IItemsCache", 
    "NyResourceCollectorTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getAvgResourcesByCollecting", 
    "getCollectingCooldownTime"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBaseCollectAmount", 
    "getCooldown", 
    "getExtraCollectAmount", 
    "getType", 
    "setBaseCollectAmount", 
    "setCooldown", 
    "setExtraCollectAmount", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getBaseCollectAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getExtraCollectAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setBaseCollectAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setExtraCollectAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceCollectorTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectorTooltipType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.getAvgResourcesByCollecting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.getCollectingCooldownTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getBaseCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getExtraCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setExtraCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setBaseCollectAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.getCooldown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.HoResourceCollectorTooltipModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_collector_tooltip.NyResourceCollectorTooltip.viewModel (Runtime property descriptor)