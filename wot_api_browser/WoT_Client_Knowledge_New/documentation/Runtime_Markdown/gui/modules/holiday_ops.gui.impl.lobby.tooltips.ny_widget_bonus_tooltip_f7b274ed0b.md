# holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip
- **Objects:** 81
- **Updated:** 2026-12-02 11:19:35

## Objects

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_widget_bonus_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleBonusesConsts", 
    "EconomicBonusHelper", 
    "HoEconomicBonusModel", 
    "HoWidgetBonusTooltipModel", 
    "HolidayOpsAtmospherePresenter", 
    "IItemsCache", 
    "NyWidgetBonusTooltip", 
    "R", 
    "TooltipState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getBonusStatus", 
    "getXpBonusNameByID", 
    "toPrettyCumulativeBonusValue", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.BattleBonusesConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getMaxBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getLevel", 
    "getSelectedBonusName", 
    "getSelectedBonusValue", 
    "getTooltipState", 
    "setEconomicBonuses", 
    "setLevel", 
    "setSelectedBonusName", 
    "setSelectedBonusValue", 
    "setTooltipState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getTooltipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setTooltipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyWidgetBonusTooltip__tooltipState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.R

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LEVELERROR", 
    "NORMAL", 
    "VEHICLEERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.getBonusStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, maxReachedLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.getXpBonusNameByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpBonusID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.toPrettyCumulativeBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.BattleBonusesConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getTooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setTooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)