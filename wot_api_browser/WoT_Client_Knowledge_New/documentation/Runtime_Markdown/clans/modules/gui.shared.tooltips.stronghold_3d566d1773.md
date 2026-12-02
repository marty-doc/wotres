# gui.shared.tooltips.stronghold

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.shared.tooltips.stronghold
- **Objects:** 27
- **Updated:** 2026-12-02 11:17:20

## Objects

### gui.shared.tooltips.stronghold

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/stronghold.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BLOCKS_TOOLTIP_TYPES", 
    "BlocksTooltipData", 
    "R", 
    "ReserveTooltipData", 
    "StrongholdTooltipData", 
    "TOOLTIP_TYPE", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "formatters", 
    "getReserveNameVO", 
    "int2roman", 
    "logging", 
    "paramsFormatters", 
    "params_helper", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BLOCKS_TOOLTIP_TYPES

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._getContentMargin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._getHighLightType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._getWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._setContentMargin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._setMargins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData._setWidth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData.addAdvancedBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, disableAnim)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.BlocksTooltipData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.BlocksTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.tooltips.stronghold.ReserveTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BIG_GLOW_ICON_SUFFIX", 
    "BIG_ICON_SUFFIX", 
    "LEVELS_WITHOUT_GLOW", 
    "_ReserveTooltipData__getAdditionalParamsBlock", 
    "_ReserveTooltipData__getHeaderBlock", 
    "_ReserveTooltipData__getMainParamsBlock", 
    "_ReserveTooltipData__getReserveIconName", 
    "_ReserveTooltipData__packParameterBlock", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.stronghold.StrongholdTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getAdditionalParamsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, name, level, count, isPlayerLegionary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getMainParamsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getReserveIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__packParameterBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value, measureUnits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.ReserveTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.ReserveTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.StrongholdTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getData", 
    "_getEntity"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.StrongholdTooltipData._getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.StrongholdTooltipData"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.StrongholdTooltipData._getEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.stronghold.StrongholdTooltipData"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.TOOLTIP_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.tooltips.stronghold.getReserveNameVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.tooltips.stronghold.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.tooltips.stronghold.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.stronghold - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.tooltips.stronghold - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.tooltips.stronghold.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.stronghold - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.stronghold.StrongholdTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.stronghold.StrongholdTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.StrongholdTooltipData._getEntity (Runtime class dictionary)
- gui.shared.tooltips.stronghold.StrongholdTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.StrongholdTooltipData._getData (Runtime class dictionary)
- gui.shared.tooltips.stronghold - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.stronghold - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.stronghold - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.stronghold - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.stronghold - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.stronghold.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **INHERITS** -> gui.shared.tooltips.stronghold.StrongholdTooltipData (Runtime class __bases__)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__packParameterBlock (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getAdditionalParamsBlock (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getMainParamsBlock (Runtime class dictionary)
- gui.shared.tooltips.stronghold.ReserveTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.stronghold.ReserveTooltipData._ReserveTooltipData__getReserveIconName (Runtime class dictionary)