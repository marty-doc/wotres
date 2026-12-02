# gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip
- **Objects:** 52
- **Updated:** 2026-12-02 11:13:41

## Objects

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tooltips/veh_post_progression_entry_point_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IItemsCache", 
    "ITEM_TYPES", 
    "R", 
    "VehPostProgressionEntryPointTooltip", 
    "VehPostProgressionEntryPointTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "filterIntCDsByItemType", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehPostProgressionEntryPointTooltip__getStatus", 
    "_VehPostProgressionEntryPointTooltip__itemsCache", 
    "_VehPostProgressionEntryPointTooltip__parentScreen", 
    "_VehPostProgressionEntryPointTooltip__vehicle", 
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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getHasVehiclesToUnlock", 
    "getHeader", 
    "getModulesExplored", 
    "getModulesTotal", 
    "getStatus", 
    "setDescription", 
    "setHasVehiclesToUnlock", 
    "setHeader", 
    "setModulesExplored", 
    "setModulesTotal", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesExplored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesExplored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.filterIntCDsByItemType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCDs, itemTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesTotal (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHasVehiclesToUnlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesTotal (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setModulesExplored (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getModulesExplored (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getHeader (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHasVehiclesToUnlock (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltipModel.setHeader (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.veh_post_progression_entry_point_tooltip.VehPostProgressionEntryPointTooltip._VehPostProgressionEntryPointTooltip__getStatus (Runtime class dictionary)