# last_stand.gui.scaleform.daapi.view.tooltips.event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.tooltips.event
- **Objects:** 174
- **Updated:** 2026-12-02 11:21:32

## Objects

### last_stand.gui.scaleform.daapi.view.tooltips.event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/tooltips/event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BLOCKS_TOOLTIP_TYPES", 
    "CommonStatsBlockConstructor", 
    "EffectsBlockConstructor", 
    "EventEffectsBlockConstructor", 
    "EventHeaderBlockConstructor", 
    "EventInventoryBlockConstructor", 
    "EventModuleBlockTooltipData", 
    "EventModuleHeaderBlockConstructor", 
    "EventShellBlockToolTipData", 
    "EventVehicleInfoTooltipData", 
    "EventVehicleInfoTooltipDataDef", 
    "HeaderBlockConstructor", 
    "IGlobalListener", 
    "InventoryBlockConstructor", 
    "ModuleBlockTooltipData", 
    "ModuleHeaderBlockConstructor", 
    "R", 
    "RES_ICONS", 
    "ShellBlockToolTipData", 
    "SimplifiedStatsBlockConstructor", 
    "StatusBlockConstructor", 
    "VehicleInfoTooltipData", 
    "absolute_import", 
    "backport", 
    "formatters", 
    "getLSConsumables", 
    "getTypeBigIconPath", 
    "makeHtmlString", 
    "text_styles", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.BLOCKS_TOOLTIP_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "LAYOUT_HORIZONTAL", 
    "LAYOUT_VERTICAL", 
    "TOOLTIP_ABILITY_BATTLE_RANK_BLOCK", 
    "TOOLTIP_ABILITY_BATTLE_RANK_ITEM_BLOCK", 
    "TOOLTIP_ACTION_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_CLIP_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_KEY_BLOCK_LINKAGE", 
    "TOOLTIP_ATLASICON_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_BADGE_INFO_BLOCK_LINKAGE", 
    "TOOLTIP_BATTLE_ROYALE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_BLUEPRINT_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_COMPLEX_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_ELITE_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LOCK_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_NORMAL_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WHITE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_BIG_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_SMALL_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_AWARD_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GOLD_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GRAY_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_BIG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LIGHT_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LINKAGE", 
    "TOOLTIP_COMPOUND_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_COUNTER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_CREW_SKILLS_BLOCK_LINKAGE", 
    "TOOLTIP_CUSTOMIZATION_ITEM_PROPERTY_BLOCK_LINKAGE", 
    "TOOLTIP_DASHLINE_ITEM_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_BATTLE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_GROUP_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGETEXT_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_NON_HISTORICAL_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_RARITY_HEADER_LINKAGE", 
    "TOOLTIP_IMAGE_TEXT_BLOCK_PROGRESSIVE_LINKAGE", 
    "TOOLTIP_ITEM_TITLE_DESC_BLOCK_LANKAGE", 
    "TOOLTIP_META_LEVEL_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_OPT_DEVICE_SLOT_BLOCK", 
    "TOOLTIP_QUEST_OR_CONDITION_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_REWARD_ITEM_BLOCK_LINKAGE", 
    "TOOLTIP_RANK_BLOCK_LINKAGE", 
    "TOOLTIP_RENDERER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_SALE_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_SESSION_STATS_EFFICIENCY_PARAM_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_EFFICIENCY_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_RESULTS_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_HEADER_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_STATUS_BLOCK", 
    "TOOLTIP_STATUS_DELTA_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BETWEEN_LINE_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_WITH_ICONS_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_WITH_BG_BLOCK_LINKAGE", 
    "TOOLTIP_TILE_LIST_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_DESC_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_VEHICLE_HEADER_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PARAMS", 
    "_CommonStatsBlockConstructor__CONDITIONAL_PARAMS", 
    "_CommonStatsBlockConstructor__OVERRIDED_PARAM_NAMES", 
    "_CommonStatsBlockConstructor__getHighlightedParams", 
    "_CommonStatsBlockConstructor__getShownParameters", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getOnUseStr", 
    "construct", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor._getOnUseStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attribs, isRemovingStun, **kpiArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getOnUseStr"
  ], 
  "bases": [
    "gui.shared.tooltips.module.EffectsBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor._getOnUseStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attribs, isRemovingStun, **kpiArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.HeaderBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getInstalledVehicles"
  ], 
  "bases": [
    "gui.shared.tooltips.module.InventoryBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor._getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getEffectsBlockConstructor", 
    "_getHeaderBlockConstructor", 
    "_getInventoryBlockConstructor"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleBlockTooltipData"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getEffectsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getHeaderBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getInventoryBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCooldownSeconds"
  ], 
  "bases": [
    "gui.shared.tooltips.module.HeaderBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor._getCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventShellBlockToolTipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.shell.ShellBlockToolTipData"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCrewIconBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleInfoTooltipData", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData._getCrewIconBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleInfoTooltipData", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener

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

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener"
}

**Additional Topics:** Events and Handlers

### last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDemountCount", 
    "_getInstalledVehicles", 
    "_getInventoryBlock", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getDemountCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getInventoryBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (count, blockData, padding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getEffectsBlockConstructor", 
    "_getHeaderBlockConstructor", 
    "_getHighLightType", 
    "_getInventoryBlockConstructor", 
    "_getStatsBlockConstructor", 
    "_invalidateWidth", 
    "_packBlocks", 
    "itemsCache", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getEffectsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getHeaderBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getInventoryBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getStatsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._invalidateWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_HeaderBlockConstructor__getOverlayData", 
    "_getCooldownSeconds", 
    "_getIcon", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._HeaderBlockConstructor__getOverlayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._getCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.R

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

**Additional Topics:** XML and Game Configuration

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ShellBlockToolTipData__getActiveShellMechanic", 
    "_ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock", 
    "_ShellBlockToolTipData__getExtraStatusBlock", 
    "_ShellBlockToolTipData__getStatsBlockConstructor", 
    "_invalidateWidth", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellMechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._invalidateWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StatusBlockConstructor__getTechTreeVehicleStatus", 
    "_StatusBlockConstructor__getVehicleStatus", 
    "_StatusBlockConstructor__lobbyContext", 
    "_getHeaderFormatter", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showCustomStates, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._getHeaderFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statusLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor"
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LEFT_PADDING", 
    "_RIGHT_PADDING", 
    "_VehicleInfoTooltipData__createStatusBlock", 
    "_VehicleInfoTooltipData__itemsCache", 
    "_VehicleInfoTooltipData__restBonusCtrl", 
    "_getCrewIconBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._VehicleInfoTooltipData__createStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, items, statsConfig, paramsConfig, valueWidth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._getCrewIconBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData"
}

**Additional Topics:** Vehicles

### last_stand.gui.scaleform.daapi.view.tooltips.event.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.tooltips.event.getTypeBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.tooltips.event.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.SimplifiedStatsBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.HeaderBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor._getOnUseStr (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EffectsBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventShellBlockToolTipData - **INHERITS** -> gui.shared.tooltips.shell.ShellBlockToolTipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._packBlocks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getHighLightType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getEffectsBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._invalidateWidth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getHeaderBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getStatsBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleBlockTooltipData._getInventoryBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getInventoryBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getDemountCount (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor._getInstalledVehicles (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.InventoryBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipData._getCrewIconBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventVehicleInfoTooltipDataDef._packBlocks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.HeaderBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventHeaderBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.InventoryBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventInventoryBlockConstructor._getInstalledVehicles (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._getCrewIconBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.VehicleInfoTooltipData._VehicleInfoTooltipData__createStatusBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData - **INHERITS** -> gui.shared.tooltips.module.ModuleBlockTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getHeaderBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getEffectsBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleBlockTooltipData._getInventoryBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.HeaderBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventModuleHeaderBlockConstructor._getCooldownSeconds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getResource (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterNation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTokenImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getMapPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getLevelIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getFilterLevel (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getNationFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._packBlocks (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._invalidateWidth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.EffectsBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.EventEffectsBlockConstructor._getOnUseStr (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._getIcon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._HeaderBlockConstructor__getOverlayData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor._getCooldownSeconds (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.tooltips.event.ModuleHeaderBlockConstructor.construct (Runtime class dictionary)