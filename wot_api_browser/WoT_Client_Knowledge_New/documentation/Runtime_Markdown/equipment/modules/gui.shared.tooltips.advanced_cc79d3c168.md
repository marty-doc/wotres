# gui.shared.tooltips.advanced

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.advanced
- **Objects:** 290
- **Updated:** 2026-12-02 11:17:11

## Objects

### gui.shared.tooltips.advanced

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/advanced.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AdvancedTooltipWithMechanics", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BaseAdvancedTooltip", 
    "BlocksTooltipData", 
    "CHASSIS_TRACK_WITHIN_TRACK", 
    "ComplexAdvanced", 
    "ComplexTooltip", 
    "DISABLED_ITEMS_ID", 
    "DecoratedTooltipWindow", 
    "DemountKit", 
    "DemountKitTooltipAdvanced", 
    "FITTING_TYPES", 
    "FakeAdvancedTooltip", 
    "HangarBoosterAdvanced", 
    "HangarModuleAdvanced", 
    "HangarShellAdvanced", 
    "ISettingsCore", 
    "ITEM_TYPES", 
    "MODULE_MOVIES", 
    "MoneyAndXpAdvanced", 
    "OptionalDevice", 
    "PREBATTLE_ACTION_NAME", 
    "R", 
    "RES_ICONS", 
    "RankedAdvanced", 
    "SHELL_MOVIES", 
    "SHELL_TYPES", 
    "SKILL_MOVIES", 
    "STORE_CONSTANTS", 
    "TANKMAN_MOVIES", 
    "TOOLTIPS", 
    "TankmanPreviewTooltipAdvanced", 
    "ToolTipBaseData", 
    "VehicleMechanicKeys", 
    "VehicleParametersAdvanced", 
    "_FOOTER_FOR_VEHICLE_MECHANICS", 
    "_getLowChargeShotFooter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "i18n", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescrText", 
    "_getMechanics"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics._getDescrText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics._getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BLOCKS_TOOLTIP_TYPES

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

### gui.shared.tooltips.advanced.BaseAdvancedTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBlocksList", 
    "_getDescrText", 
    "_packAdvancedBlocks", 
    "_packBlocks", 
    "getMovieAnimationPath"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BaseAdvancedTooltip._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BaseAdvancedTooltip._getDescrText

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.advanced.BaseAdvancedTooltip._packAdvancedBlocks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BaseAdvancedTooltip._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BaseAdvancedTooltip.getMovieAnimationPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (moviename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
}

**Additional Topics:** Animation, File System and Packages, User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData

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

### gui.shared.tooltips.advanced.BlocksTooltipData._getContentMargin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._getWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._setContentMargin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._setMargins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData._setWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData.addAdvancedBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, disableAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.BlocksTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.BlocksTooltipData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.CHASSIS_TRACK_WITHIN_TRACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleTrackWithinTrackChassis

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.tooltips.advanced.ComplexAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBlocksList"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ComplexAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ComplexAdvanced"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ComplexTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_ComplexTooltip__settingsCore", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ComplexTooltip._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ComplexTooltip"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DISABLED_ITEMS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12793

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DecoratedTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DecoratedTooltipWindow._onReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DecoratedTooltipWindow"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DecoratedTooltipWindow.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DecoratedTooltipWindow"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.bigIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.demountKitGuiType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.demountKitType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.description

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.formattedShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.getFormattedValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.getFullNameForResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.tooltips.advanced.DemountKit.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.iconInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.intCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.inventoryCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.isForSale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.longDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.nationID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKit.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.DemountKit"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKitTooltipAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.DemountKitTooltipAdvanced._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.DemountKitTooltipAdvanced"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.FITTING_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.FakeAdvancedTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBlocksList"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.FakeAdvancedTooltip._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.FakeAdvancedTooltip"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.HangarBoosterAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBlocksList"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarBoosterAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.HangarBoosterAdvanced"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarModuleAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBlocksList", 
    "_getMechanics"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarModuleAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.HangarModuleAdvanced"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarModuleAdvanced._getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.HangarModuleAdvanced"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarShellAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MODERN_SUFFIX", 
    "_NOT_PIERCING_DAMAGE", 
    "_TRAY", 
    "_getBlocksList", 
    "_getDescriptionSuffix"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarShellAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.HangarShellAdvanced"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.HangarShellAdvanced._getDescriptionSuffix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.HangarShellAdvanced"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.ISettingsCore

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

### gui.shared.tooltips.advanced.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 165, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ITEM_TYPES.customization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.ITEM_TYPES.customizationPlural

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.ITEM_TYPES.shell_kindsabbreviation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.advanced.ITEM_TYPES.tankman_roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.ITEM_TYPES.tankman_skills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.advanced.ITEM_TYPES.tankman_skills_type

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ITEM_TYPES"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.advanced.MoneyAndXpAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBlocksList", 
    "_moviesOrDescriptions"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.MoneyAndXpAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.MoneyAndXpAdvanced"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.OptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.tooltips.advanced.OptionalDevice._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.canUseDemountKit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getBigOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getDeconstructPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getHighlightType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getInstalledVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getOverlayIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getRemovalPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.getUpgradePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.hasSimilarDevicesInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isDeluxe

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isInOtherLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isInSetup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isInstalled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isModernized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isRegular

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isSimilarDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isTrophy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isUpgradable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.isUpgraded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.mayInstall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.mayPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.mayPurchaseUpgradeWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.mayRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.OptionalDevice.shortDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.OptionalDevice"
}

### gui.shared.tooltips.advanced.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.R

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

### gui.shared.tooltips.advanced.RES_ICONS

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

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.tooltips.advanced.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.tooltips.advanced.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.tooltips.advanced.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.advanced.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.advanced.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.tooltips.advanced.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.advanced.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.RankedAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBlocksList"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.advanced.RankedAdvanced._getBlocksList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.RankedAdvanced"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.tooltips.advanced.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.advanced.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.shared.tooltips.advanced.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.shared.tooltips.advanced.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.advanced.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.advanced.BaseAdvancedTooltip"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.ToolTipBaseData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "app", 
    "buildToolTip", 
    "context", 
    "getDisplayableData", 
    "getType", 
    "isDynamic"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ToolTipBaseData.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ToolTipBaseData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ToolTipBaseData.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.tooltips.advanced.ToolTipBaseData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ToolTipBaseData.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.ToolTipBaseData.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.ToolTipBaseData"
}

**Additional Topics:** User Interface

### gui.shared.tooltips.advanced.VehicleMechanicKeys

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

### gui.shared.tooltips.advanced.VehicleParametersAdvanced

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_movies", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced.VehicleParametersAdvanced.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.advanced.VehicleParametersAdvanced"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.advanced._getLowChargeShotFooter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.tooltips.advanced.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.advanced.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.advanced.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.advanced.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.advanced.HangarShellAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics (Runtime class __bases__)
- gui.shared.tooltips.advanced.HangarShellAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.HangarShellAdvanced._getDescriptionSuffix (Runtime class dictionary)
- gui.shared.tooltips.advanced.HangarShellAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.HangarShellAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **INHERITS** -> gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.level (Runtime property descriptor)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.tooltips.advanced.OptionalDevice - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.tooltips.advanced.ToolTipBaseData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ToolTipBaseData.app (Runtime property descriptor)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ToolTipBaseData.getType (Runtime class dictionary)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.ToolTipBaseData.context (Runtime property descriptor)
- gui.shared.tooltips.advanced.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics._getDescrText (Runtime class dictionary)
- gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics._getMechanics (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.tooltips.advanced.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.tooltips.advanced - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.advanced.FITTING_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.tooltips.advanced - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.advanced.ComplexAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.ComplexAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ComplexAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.advanced.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.advanced.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.FakeAdvancedTooltip - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.FakeAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.FakeAdvancedTooltip._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **INHERITS** -> gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.itemTypeName (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.getSellPrice (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.itemTypeID (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.description (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.getOverlayType (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.longDescription (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.iconInfo (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.shortDescription (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.isForSale (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.demountKitType (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.icon (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.userName (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.intCD (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKit.getIcon (Runtime class dictionary)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.inventoryCount (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.nationID (Runtime property descriptor)
- gui.shared.tooltips.advanced.DemountKit - **DECLARES_PROPERTY** -> gui.shared.tooltips.advanced.DemountKit.bigIcon (Runtime property descriptor)
- gui.shared.tooltips.advanced.ComplexTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.advanced.ComplexTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.ComplexTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.advanced.VehicleParametersAdvanced - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.advanced.VehicleParametersAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.VehicleParametersAdvanced.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.advanced.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.DemountKitTooltipAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.DemountKitTooltipAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DemountKitTooltipAdvanced._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.advanced.RankedAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.RankedAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.RankedAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.HangarBoosterAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.HangarBoosterAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.HangarBoosterAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip._getDescrText (Runtime class dictionary)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip.getMovieAnimationPath (Runtime class dictionary)
- gui.shared.tooltips.advanced.BaseAdvancedTooltip - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip._packAdvancedBlocks (Runtime class dictionary)
- gui.shared.tooltips.advanced.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.shared.tooltips.advanced.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.shared.tooltips.advanced.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.shared.tooltips.advanced - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.advanced.MoneyAndXpAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.MoneyAndXpAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.MoneyAndXpAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.advanced.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.advanced.HangarModuleAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.AdvancedTooltipWithMechanics (Runtime class __bases__)
- gui.shared.tooltips.advanced.HangarModuleAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.HangarModuleAdvanced._getBlocksList (Runtime class dictionary)
- gui.shared.tooltips.advanced.HangarModuleAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.HangarModuleAdvanced._getMechanics (Runtime class dictionary)
- gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced - **INHERITS** -> gui.shared.tooltips.advanced.BaseAdvancedTooltip (Runtime class __bases__)
- gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced - **DECLARES_METHOD** -> gui.shared.tooltips.advanced.TankmanPreviewTooltipAdvanced._packBlocks (Runtime class dictionary)