# gui.impl.lobby.vehicle_compare.upgrades_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.upgrades_panel
- **Objects:** 61
- **Updated:** 2026-12-02 11:14:04

## Objects

### gui.impl.lobby.vehicle_compare.upgrades_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/upgrades_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CompareUpgradesPanelView", 
    "CompareUpgradesPanelViewModel", 
    "IItemsCache", 
    "PostProgressionCompletion", 
    "R", 
    "UpgradesModel", 
    "UpgradesState", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "args2params", 
    "cmp_helpers", 
    "dependency", 
    "getFullProgressionState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_CompareUpgradesPanelView__createUpgradesModel", 
    "_CompareUpgradesPanelView__getSelectedState", 
    "_CompareUpgradesPanelView__hasPartialUpgrades", 
    "_CompareUpgradesPanelView__itemsCache", 
    "_CompareUpgradesPanelView__onSelectUpgrades", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__createUpgradesModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__getSelectedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__hasPartialUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__onSelectUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getUpgrades", 
    "getUpgradesType", 
    "onSelectUpgrades", 
    "setUpgrades"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgradesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.setUpgrades

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.R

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

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getState", 
    "setIsSelected", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FULL_UPGRADES", 
    "PARTIAL_UPGRADES", 
    "ZERO_UPGRADES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags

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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl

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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings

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

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.upgrades_panel.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.upgrades_panel.getFullProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.UpgradesModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.upgrades_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgradesType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.getUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel.setUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__onSelectUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__createUpgradesModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__hasPartialUpgrades (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.CompareUpgradesPanelView._CompareUpgradesPanelView__getSelectedState (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.upgrades_panel.PostProgressionCompletion._member_type_ (Runtime class dictionary)