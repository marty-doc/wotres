# gui.impl.lobby.achievements.tooltips.kpi_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.achievements.tooltips.kpi_tooltip
- **Objects:** 53
- **Updated:** 2026-12-02 11:10:29

## Objects

### gui.impl.lobby.achievements.tooltips.kpi_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/achievements/tooltips/kpi_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IItemsCache", 
    "KPITooltip", 
    "KPITypes", 
    "KPI_STATTS", 
    "KpiTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getFormattedValue"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_KPITooltip__getStats", 
    "_KPITooltip__getVehicleInfo", 
    "_KPITooltip__itemsCache", 
    "_KPITooltip__kpiType", 
    "_KPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kpiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSISTANCE", 
    "BATTLES", 
    "BLOCKED", 
    "DAMAGE", 
    "DESTROYED", 
    "EXPERIENCE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAvgValue", 
    "getIsPremiumIGR", 
    "getKpiType", 
    "getMaxValue", 
    "getTankName", 
    "setAvgValue", 
    "setIsPremiumIGR", 
    "setKpiType", 
    "setMaxValue", 
    "setTankName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getAvgValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getIsPremiumIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getKpiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setAvgValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setIsPremiumIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setKpiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setMaxValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setTankName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.R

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.getFormattedValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getStats (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setIsPremiumIGR (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setAvgValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getKpiType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setTankName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setKpiType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getIsPremiumIGR (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getTankName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getAvgValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)