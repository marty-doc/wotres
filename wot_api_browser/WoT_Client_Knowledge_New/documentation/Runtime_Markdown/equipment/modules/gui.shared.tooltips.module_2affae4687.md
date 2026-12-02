# gui.shared.tooltips.module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.module
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:18

## Objects

### gui.shared.tooltips.module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 134, 
  "attribute_names": [
    "AIMING_TIME_PROP_NAME", 
    "AUTO_RELOAD_PROP_NAME", 
    "AmmunitionEmptyBlockTooltipData", 
    "AmmunitionSlotSpecTooltipData", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BURST_COUNT", 
    "BURST_FIRE_RATE", 
    "BURST_SIZE", 
    "BURST_TIME_INTERVAL", 
    "BlocksTooltipData", 
    "CONTINUOUS_DAMAGE_PER_SECOND", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "CURRENCY_SETTINGS", 
    "CommonStatsBlockConstructor", 
    "ComplexFormatter", 
    "ComplexKPIIterator", 
    "Currency", 
    "DISPERSION_RADIUS", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "DeluxKPIFormatter", 
    "DeluxKPIIterator", 
    "EffectsBlockConstructor", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_CLIP", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_CLIP", 
    "GUN_DUAL_GUN", 
    "GUN_TWIN_GUN", 
    "HeaderBlockConstructor", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "ILoadoutController", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IWotPlusController", 
    "InventoryBlockConstructor", 
    "KpiFormatter", 
    "KpiIterator", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "ModernizedKPIComplexFormatter", 
    "ModernizedKPIIterator", 
    "ModuleBlockTooltipData", 
    "ModuleHeaderBlockConstructor", 
    "ModuleReplaceBlockConstructor", 
    "ModuleTooltipBlockConstructor", 
    "NODE_STATE_FLAGS", 
    "OptDeviceEffectsBlockConstructor", 
    "OptDeviceEmptyBlockTooltipData", 
    "OptDeviceSlotsHeaderBlockConstructor", 
    "PriceBlockConstructor", 
    "R", 
    "RELOAD_MAGAZINE_TIME_PROP_NAME", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "REQ_CRITERIA", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "RegularKPIFormatter", 
    "RegularKPIIterator", 
    "SHELLS_COUNT_PROP_NAME", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SimpleKPIIterator", 
    "SimplifiedBarVO", 
    "SimplifiedStatsBlockConstructor", 
    "SlotCategories", 
    "SpecializationModel", 
    "StatusBlockConstructor", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_TYPE", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TWIN_GUN_RELOAD_ONE_GUN_TIME", 
    "TWIN_GUN_RELOAD_TWO_GUN_TIME", 
    "TankSetupConstants", 
    "TrophyKPIComplexFormatter", 
    "TrophyKPIIterator", 
    "TwoColumnsStatsBlockConstructor", 
    "VehicleMechanicKeys", 
    "_AUTOCANNON_SHOT_DISTANCE", 
    "_DEFAULT_PADDING", 
    "_EMPTY_TOOLTIP_WIDTH", 
    "_LOW_CHARGE_SHOT_TOOLTIP_WIDTH", 
    "_MECHANICS_IMAGE_ROOT", 
    "_MECHANICS_TEXT_ROOT", 
    "_OPT_DEVICE_SELECTED_SPEC_ALPHA", 
    "_OPT_DEVICE_SPEC_ALPHA", 
    "_TOOLTIP_WIDTH", 
    "_getSpecsDescAndText", 
    "_logger", 
    "_ms", 
    "_packSpecsIconsBlockData", 
    "absolute_import", 
    "backport", 
    "backport_r", 
    "bonus_helper", 
    "dependency", 
    "filter", 
    "first", 
    "formatters", 
    "getComplexStatusWULF", 
    "getKpiValueString", 
    "getUnlockPrice", 
    "hasFreeDeluxeEquipDemountPromo", 
    "hasFreeEquipDemountPromo", 
    "hasVehicleDescrMechanic", 
    "icons", 
    "isItemBuyPriceAvailable", 
    "itervalues", 
    "logging", 
    "makePriceBlock", 
    "makeRemovalPriceBlock", 
    "next", 
    "params_formatters", 
    "params_helper", 
    "range", 
    "text_styles", 
    "typing", 
    "viewvalues", 
    "zip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.AIMING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

aimingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.tooltips.module.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BODY", 
    "_HEADER", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spec, isDyn, isClickable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BLOCKS_TOOLTIP_TYPES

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

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BURST_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BURST_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstSize

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BURST_TIME_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstTimeInterval

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getContentMargin", 
    "_getHighLightType", 
    "_getWidth", 
    "_packBlocks", 
    "_setContentMargin", 
    "_setMargins", 
    "_setWidth", 
    "addAdvancedBlock", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._getContentMargin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._getWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._setContentMargin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._setMargins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData._setWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData.addAdvancedBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, disableAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.BlocksTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CONTINUOUS_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.tooltips.module.CONTINUOUS_SHOTS_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

continuousShotsPerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CURRENCY_SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BUY_BPCOIN_PRICE", 
    "BUY_CREDITS_PRICE", 
    "BUY_CRYSTAL_PRICE", 
    "BUY_EVENT_COIN_PRICE", 
    "BUY_GOLD_PRICE", 
    "DECONSTRUCT_EQUIPCOINS_PRICE", 
    "REMOVAL_CREDITS_PRICE", 
    "REMOVAL_CRYSTAL_PRICE", 
    "REMOVAL_EQUIPCOINS_PRICE", 
    "REMOVAL_GOLD_PRICE", 
    "RENT_CREDITS_PRICE", 
    "RENT_GOLD_PRICE", 
    "RESTORE_PRICE", 
    "SELL_PRICE", 
    "UNLOCK_PRICE", 
    "UPGRADABLE_CREDITS_PRICE", 
    "UPGRADABLE_EQUIPCOINS_PRICE", 
    "_CURRENCY_SETTINGS__BUY_SETTINGS", 
    "_CURRENCY_SETTINGS__DECONSTRUCT_SETTINGS", 
    "_CURRENCY_SETTINGS__REMOVAL_SETTINGS", 
    "_CURRENCY_SETTINGS__RENT_SETTINGS", 
    "_CURRENCY_SETTINGS__UPGRADABLE_SETTINGS", 
    "getBuySetting", 
    "getDeconstracutSetting", 
    "getRemovalSetting", 
    "getRentSetting", 
    "getUpgradableSetting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CURRENCY_SETTINGS.getBuySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CURRENCY_SETTINGS"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CURRENCY_SETTINGS.getDeconstracutSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CURRENCY_SETTINGS"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CURRENCY_SETTINGS.getRemovalSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CURRENCY_SETTINGS"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CURRENCY_SETTINGS.getRentSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CURRENCY_SETTINGS"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CURRENCY_SETTINGS.getUpgradableSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CURRENCY_SETTINGS"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.CommonStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CommonStatsBlockConstructor__getExtraStatusBlock", 
    "_getHeaderBlock", 
    "_getValueBlock", 
    "_getValueComparator", 
    "_packParamBlock", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getExtraStatusBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, module, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.CommonStatsBlockConstructor._getHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CommonStatsBlockConstructor._getValueBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, comparator, colorScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CommonStatsBlockConstructor._getValueComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CommonStatsBlockConstructor._packParamBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.CommonStatsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.CommonStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ComplexKPIIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getColumsCount", 
    "getCurrentIndex", 
    "getKPIs"
  ], 
  "bases": [
    "gui.shared.tooltips.module.KpiIterator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ComplexKPIIterator.getColumsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ComplexKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ComplexKPIIterator.getCurrentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ComplexKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ComplexKPIIterator.getKPIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ComplexKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DISPERSION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispertionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.tooltips.module.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.tooltips.module.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DeluxKPIFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDescription", 
    "getValues"
  ], 
  "bases": [
    "gui.shared.tooltips.module.KpiFormatter"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DeluxKPIFormatter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.DeluxKPIFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DeluxKPIFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.DeluxKPIFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DeluxKPIIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "formatter"
  ], 
  "bases": [
    "gui.shared.tooltips.module.SimpleKPIIterator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.DeluxKPIIterator.formatter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.DeluxKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.EffectsBlockConstructor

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

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.EffectsBlockConstructor._getOnUseStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attribs, isRemovingStun, **kpiArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.EffectsBlockConstructor"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.EffectsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.EffectsBlockConstructor"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, errCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.shared.tooltips.module.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_CAN_BE_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_CAN_BE_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_CAN_BE_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_CAN_BE_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_CLIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.GUN_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.HeaderBlockConstructor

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

**Additional Topics:** User Interface

### gui.shared.tooltips.module.HeaderBlockConstructor._HeaderBlockConstructor__getOverlayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.HeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.HeaderBlockConstructor._getCooldownSeconds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.HeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.HeaderBlockConstructor._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.HeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.HeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.HeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache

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

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.tooltips.module.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILoadoutController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.tooltips.module.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.tooltips.module.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.tooltips.module.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.module.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.tooltips.module.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.shared.tooltips.module.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.shared.tooltips.module.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.shared.tooltips.module.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.shared.tooltips.module.InventoryBlockConstructor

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

**Additional Topics:** User Interface

### gui.shared.tooltips.module.InventoryBlockConstructor._getDemountCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.InventoryBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.InventoryBlockConstructor._getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, inventoryVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.InventoryBlockConstructor"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.InventoryBlockConstructor._getInventoryBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (count, blockData, padding)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.InventoryBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.InventoryBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.InventoryBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.KpiFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getColumnsCount", 
    "getDescription", 
    "getValues", 
    "isHeaderShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.KpiFormatter.getColumnsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.KpiFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.KpiFormatter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.KpiFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.KpiFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.KpiFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.KpiFormatter.isHeaderShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.KpiFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.tooltips.module.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.shared.tooltips.module.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.shared.tooltips.module.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.module.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.module.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.shared.tooltips.module.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.ModernizedKPIComplexFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "headerResTemplate"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ComplexFormatter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData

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

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._getEffectsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._getHeaderBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._getInventoryBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._getStatsBlockConstructor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleBlockTooltipData._invalidateWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface, Security and Validation

### gui.shared.tooltips.module.ModuleBlockTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleHeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIcon", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleHeaderBlockConstructor._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleHeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleReplaceBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleReplaceBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleReplaceBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleTooltipBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AUTO_RELOAD_GUN_MODULE_PARAM", 
    "AUTO_SHOOT_GUN_MODULE_PARAM", 
    "CALIBER", 
    "CLIP_GUN_MODULE_PARAM", 
    "COOLDOWN_SECONDS", 
    "DEFAULT_PARAM", 
    "DUAL_ACCURACY_MODULE_PARAM", 
    "DUAL_GUN_MODULE_PARAM", 
    "HIGHLIGHT_MODULE_PARAMS", 
    "MAX_INSTALLED_LIST_LEN", 
    "MODULE_PARAMS", 
    "MUTABLE_DAMAGE_MODULE_PARAM", 
    "RELOAD_COOLDOWN_SECONDS", 
    "ROCKET_ACCELERATION_ENGINE_MODULE_PARAM", 
    "TURBOSHAFT_ENGINE_MODULE_PARAM", 
    "TWIN_GUN_MODULE_PARAM", 
    "WEIGHT_MODULE_PARAM", 
    "construct", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.ModuleTooltipBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.NODE_STATE_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_OptDeviceEffectsBlockConstructor__getIterator", 
    "_OptDeviceEffectsBlockConstructor__neutralFatTextStyle", 
    "_bonusStyleTextStyle", 
    "addKPITable", 
    "construct", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._OptDeviceEffectsBlockConstructor__getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, configuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._OptDeviceEffectsBlockConstructor__neutralFatTextStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor"
}

**Additional Topics:** Vehicle Customization, Visual Effects, User Interface, Localization and Text

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._bonusStyleTextStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor"
}

**Additional Topics:** Vehicle Customization, Visual Effects, User Interface, Localization and Text

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor.addKPITable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor"
}

**Additional Topics:** Visual Effects, User Interface

### gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OptDeviceSlotsHeaderBlockConstructor__getOverlayData", 
    "_OptDeviceSlotsHeaderBlockConstructor__loadoutController", 
    "_getIcon", 
    "_getInstalledModule", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._OptDeviceSlotsHeaderBlockConstructor__getOverlayData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._getInstalledModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.PriceBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "construct", 
    "wotPlusController"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.PriceBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.PriceBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.tooltips.module.RELOAD_MAGAZINE_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadMagazineTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.module.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.tooltips.module.RegularKPIFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getColumnsCount", 
    "getDescription", 
    "getValues"
  ], 
  "bases": [
    "gui.shared.tooltips.module.KpiFormatter"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIFormatter.getColumnsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.RegularKPIFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIFormatter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.RegularKPIFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIFormatter.getValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.RegularKPIFormatter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "formatter", 
    "getCurrentIndex"
  ], 
  "bases": [
    "gui.shared.tooltips.module.SimpleKPIIterator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIIterator.formatter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.RegularKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.RegularKPIIterator.getCurrentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.RegularKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SHELLS_COUNT_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellsCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.module.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.module.SHELL_RELOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellReloadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.module.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimpleKPIIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCurrentIndex", 
    "getKPIs"
  ], 
  "bases": [
    "gui.shared.tooltips.module.KpiIterator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimpleKPIIterator.getCurrentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SimpleKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimpleKPIIterator.getKPIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SimpleKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimplifiedBarVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimplifiedStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SimplifiedStatsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SimplifiedStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SlotCategories

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.SpecializationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY", 
    "_initialize", 
    "getIsClickable", 
    "getIsCorrect", 
    "getName", 
    "setIsClickable", 
    "setIsCorrect", 
    "setName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.getIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.getIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.setIsClickable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.setIsCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.SpecializationModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.SpecializationModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.module.StatusBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StatusBlockConstructor__getInstalledVehiclesBlock", 
    "_getResearchPageStatus", 
    "_getStatus", 
    "_packStatusBlock", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ModuleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.StatusBlockConstructor._StatusBlockConstructor__getInstalledVehiclesBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, installedVehicles, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.StatusBlockConstructor"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module.StatusBlockConstructor._getResearchPageStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.StatusBlockConstructor"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.module.StatusBlockConstructor._getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.StatusBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.StatusBlockConstructor._packStatusBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.StatusBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.StatusBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.StatusBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TOOLTIP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TWIN_GUN_RELOAD_ONE_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSingleGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TWIN_GUN_RELOAD_TWO_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeTwinGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TrophyKPIComplexFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "headerResTemplate"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ComplexFormatter"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TrophyKPIIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TrophyKPIIterator__itemsCache", 
    "formatter"
  ], 
  "bases": [
    "gui.shared.tooltips.module.ComplexKPIIterator"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TrophyKPIIterator.formatter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.TrophyKPIIterator"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getHeaderBlock", 
    "_getValueBlock", 
    "_getValueComparator", 
    "_packParamBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.module.CommonStatsBlockConstructor"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getValueBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, comparator, colorScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getValueComparator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._packParamBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, value, highlight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.module._AUTOCANNON_SHOT_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._DEFAULT_PADDING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._LOW_CHARGE_SHOT_TOOLTIP_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

540

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._MECHANICS_TEXT_ROOT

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

**Additional Topics:** XML and Game Configuration, User Interface, Localization and Text, Resources and Configuration

### gui.shared.tooltips.module._OPT_DEVICE_SELECTED_SPEC_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._OPT_DEVICE_SPEC_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._TOOLTIP_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

468

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._getSpecsDescAndText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (categories)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.module._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.tooltips.module._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module._packSpecsIconsBlockData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.filter"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.getComplexStatusWULF

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (statusKey, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.getKpiValueString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.getUnlockPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.hasFreeDeluxeEquipDemountPromo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.hasFreeEquipDemountPromo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.module.isItemBuyPriceAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, itemPrice, shop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.makePriceBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.makeRemovalPriceBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.next

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.module.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.module.zip"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.tooltips.module.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.tooltips.module.ModuleHeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleHeaderBlockConstructor._getIcon (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleHeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.SimpleKPIIterator - **INHERITS** -> gui.shared.tooltips.module.KpiIterator (Runtime class __bases__)
- gui.shared.tooltips.module.SimpleKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.SimpleKPIIterator.getKPIs (Runtime class dictionary)
- gui.shared.tooltips.module.SimpleKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.SimpleKPIIterator.getCurrentIndex (Runtime class dictionary)
- gui.shared.tooltips.module.ModernizedKPIComplexFormatter - **INHERITS** -> gui.shared.tooltips.module.ComplexFormatter (Runtime class __bases__)
- gui.shared.tooltips.module.StatusBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.StatusBlockConstructor._StatusBlockConstructor__getInstalledVehiclesBlock (Runtime class dictionary)
- gui.shared.tooltips.module.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.StatusBlockConstructor._packStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.module.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.StatusBlockConstructor._getStatus (Runtime class dictionary)
- gui.shared.tooltips.module.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.StatusBlockConstructor._getResearchPageStatus (Runtime class dictionary)
- gui.shared.tooltips.module.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.StatusBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.impl.backport.backport_r (Runtime module namespace reference)
- gui.shared.tooltips.module.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._getIcon (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._OptDeviceSlotsHeaderBlockConstructor__getOverlayData (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor._getInstalledModule (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceSlotsHeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.zip - **DECLARES_METHOD** -> gui.shared.tooltips.module.zip.next (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.tooltips.module.InventoryBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.InventoryBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.InventoryBlockConstructor._getInventoryBlock (Runtime class dictionary)
- gui.shared.tooltips.module.InventoryBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.InventoryBlockConstructor._getDemountCount (Runtime class dictionary)
- gui.shared.tooltips.module.InventoryBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.InventoryBlockConstructor._getInstalledVehicles (Runtime class dictionary)
- gui.shared.tooltips.module.InventoryBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.InventoryBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor._getValueBlock (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getExtraStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor._getValueComparator (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor._getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.CommonStatsBlockConstructor._packParamBlock (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.module.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.module - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.module.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.items_parameters.bonus_helper (Runtime module namespace reference)
- gui.shared.tooltips.module.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.module.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.module.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.module.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.tooltips.module.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.module.PriceBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.PriceBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.PriceBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleTooltipBlockConstructor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.ModuleTooltipBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._OptDeviceEffectsBlockConstructor__neutralFatTextStyle (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._OptDeviceEffectsBlockConstructor__getIterator (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor._bonusStyleTextStyle (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor.addKPITable (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEffectsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.header_level (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.nations (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.tank_params (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.contextmenu (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.tankmen (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.denunciation (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.datetime_months (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.classesShort (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.levels_roman (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.levels (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.module.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.module.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.tooltips.module.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.module.ILoadoutController - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.ILoadoutController.interactor (Runtime property descriptor)
- gui.shared.tooltips.module.ILoadoutController - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.shared.tooltips.module.ILoadoutController - **DECLARES_METHOD** -> gui.shared.tooltips.module.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.shared.tooltips.module.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.module.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.tooltips.module.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.tooltips.module.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.tooltips.module.RegularKPIIterator - **INHERITS** -> gui.shared.tooltips.module.SimpleKPIIterator (Runtime class __bases__)
- gui.shared.tooltips.module.RegularKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.RegularKPIIterator.getCurrentIndex (Runtime class dictionary)
- gui.shared.tooltips.module.RegularKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.RegularKPIIterator.formatter (Runtime class dictionary)
- gui.shared.tooltips.module.SimplifiedBarVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.tooltips.module.RegularKPIFormatter - **INHERITS** -> gui.shared.tooltips.module.KpiFormatter (Runtime class __bases__)
- gui.shared.tooltips.module.RegularKPIFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.RegularKPIFormatter.getColumnsCount (Runtime class dictionary)
- gui.shared.tooltips.module.RegularKPIFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.RegularKPIFormatter.getDescription (Runtime class dictionary)
- gui.shared.tooltips.module.RegularKPIFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.RegularKPIFormatter.getValues (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.module.KpiFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.KpiFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiFormatter.getColumnsCount (Runtime class dictionary)
- gui.shared.tooltips.module.KpiFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiFormatter.isHeaderShown (Runtime class dictionary)
- gui.shared.tooltips.module.KpiFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiFormatter.getDescription (Runtime class dictionary)
- gui.shared.tooltips.module.KpiFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiFormatter.getValues (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.module.DeluxKPIFormatter - **INHERITS** -> gui.shared.tooltips.module.KpiFormatter (Runtime class __bases__)
- gui.shared.tooltips.module.DeluxKPIFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.DeluxKPIFormatter.getDescription (Runtime class dictionary)
- gui.shared.tooltips.module.DeluxKPIFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.DeluxKPIFormatter.getValues (Runtime class dictionary)
- gui.shared.tooltips.module.SimplifiedStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.SimplifiedStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.SimplifiedStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.module.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.filter - **DECLARES_METHOD** -> gui.shared.tooltips.module.filter.next (Runtime class dictionary)
- gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.AmmunitionSlotSpecTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.module.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.HeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.HeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.HeaderBlockConstructor._getIcon (Runtime class dictionary)
- gui.shared.tooltips.module.HeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.HeaderBlockConstructor._HeaderBlockConstructor__getOverlayData (Runtime class dictionary)
- gui.shared.tooltips.module.HeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.HeaderBlockConstructor._getCooldownSeconds (Runtime class dictionary)
- gui.shared.tooltips.module.HeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.HeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.DeluxKPIIterator - **INHERITS** -> gui.shared.tooltips.module.SimpleKPIIterator (Runtime class __bases__)
- gui.shared.tooltips.module.DeluxKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.DeluxKPIIterator.formatter (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.module.TrophyKPIIterator - **INHERITS** -> gui.shared.tooltips.module.ComplexKPIIterator (Runtime class __bases__)
- gui.shared.tooltips.module.TrophyKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.TrophyKPIIterator.formatter (Runtime class dictionary)
- gui.shared.tooltips.module.TrophyKPIComplexFormatter - **INHERITS** -> gui.shared.tooltips.module.ComplexFormatter (Runtime class __bases__)
- gui.shared.tooltips.module.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.EffectsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.EffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.EffectsBlockConstructor._getOnUseStr (Runtime class dictionary)
- gui.shared.tooltips.module.EffectsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.EffectsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexKPIIterator - **INHERITS** -> gui.shared.tooltips.module.KpiIterator (Runtime class __bases__)
- gui.shared.tooltips.module.ComplexKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexKPIIterator.getColumsCount (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexKPIIterator.getKPIs (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexKPIIterator.getCurrentIndex (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleReplaceBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.ModuleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.ModuleReplaceBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleReplaceBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.module.CommonStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getValueBlock (Runtime class dictionary)
- gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._packParamBlock (Runtime class dictionary)
- gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getValueComparator (Runtime class dictionary)
- gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.module.TwoColumnsStatsBlockConstructor._getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._getEffectsBlockConstructor (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._invalidateWidth (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._getHeaderBlockConstructor (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._getStatsBlockConstructor (Runtime class dictionary)
- gui.shared.tooltips.module.ModuleBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModuleBlockTooltipData._getInventoryBlockConstructor (Runtime class dictionary)
- gui.shared.tooltips.module.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.module.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.module.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.module.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.module.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.module.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.OptDeviceEmptyBlockTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.module.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.module.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.module.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.module.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.shared.tooltips.module.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.module.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.setName (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.setIsClickable (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.getName (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.getIsClickable (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.setIsCorrect (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel.getIsCorrect (Runtime class dictionary)
- gui.shared.tooltips.module.SpecializationModel - **DECLARES_METHOD** -> gui.shared.tooltips.module.SpecializationModel._initialize (Runtime class dictionary)
- gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.module.AmmunitionEmptyBlockTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.module - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.tooltips.module.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.tooltips.module.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.module.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.module.KpiIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.KpiIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiIterator.getKPIs (Runtime class dictionary)
- gui.shared.tooltips.module.KpiIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiIterator.getCurrentIndex (Runtime class dictionary)
- gui.shared.tooltips.module.KpiIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.KpiIterator.formatter (Runtime class dictionary)
- gui.shared.tooltips.module.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.tooltips.module.TankSetupConstants - **DECLARES_METHOD** -> gui.shared.tooltips.module.TankSetupConstants._initialize (Runtime class dictionary)
- gui.shared.tooltips.module.ModernizedKPIIterator - **INHERITS** -> gui.shared.tooltips.module.ComplexKPIIterator (Runtime class __bases__)
- gui.shared.tooltips.module.ModernizedKPIIterator - **DECLARES_METHOD** -> gui.shared.tooltips.module.ModernizedKPIIterator.formatter (Runtime class dictionary)
- gui.shared.tooltips.module.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.module.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.module.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.tooltips.module.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.module.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.tooltips.module.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.module.Currency.convertExternal (Runtime class dictionary)
- gui.shared.tooltips.module.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.shared.tooltips.module.range - **DECLARES_METHOD** -> gui.shared.tooltips.module.range.count (Runtime class dictionary)
- gui.shared.tooltips.module.range - **DECLARES_METHOD** -> gui.shared.tooltips.module.range.index (Runtime class dictionary)
- gui.shared.tooltips.module.range - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.range.stop (Runtime property descriptor)
- gui.shared.tooltips.module.range - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.range.start (Runtime property descriptor)
- gui.shared.tooltips.module.range - **DECLARES_PROPERTY** -> gui.shared.tooltips.module.range.step (Runtime property descriptor)
- gui.shared.tooltips.module.range - **DECLARES_METHOD** -> gui.shared.tooltips.module.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.tooltips.module.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.tooltips.module.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexFormatter - **INHERITS** -> gui.shared.tooltips.module.KpiFormatter (Runtime class __bases__)
- gui.shared.tooltips.module.ComplexFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexFormatter.getHeaderValues (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexFormatter.getDescription (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexFormatter.getValues (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexFormatter.getColumnsCount (Runtime class dictionary)
- gui.shared.tooltips.module.ComplexFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.module.ComplexFormatter.isHeaderShown (Runtime class dictionary)