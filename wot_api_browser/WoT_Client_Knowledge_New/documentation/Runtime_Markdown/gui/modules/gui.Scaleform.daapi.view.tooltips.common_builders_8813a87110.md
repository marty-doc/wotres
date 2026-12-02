# gui.Scaleform.daapi.view.tooltips.common_builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.tooltips.common_builders
- **Objects:** 40
- **Updated:** 2026-12-02 11:03:21

## Objects

### gui.Scaleform.daapi.view.tooltips.common_builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/tooltips/common_builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AdvancedDataBuilder", 
    "AdvancedHeaderMoneyAndXpBuilder", 
    "CURRENCIES_CONSTANTS", 
    "DataBuilder", 
    "DefaultFormatBuilder", 
    "DiscountInfoTooltipContentWindowData", 
    "DogTagInfoTooltip", 
    "HeaderMoneyAndXpBuilder", 
    "LimitedDiscountInfoTooltipContentWindowData", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipWindowBuilder", 
    "VehicleFilterTooltip", 
    "absolute_import", 
    "advanced", 
    "common", 
    "contexts", 
    "getTooltipBuilders", 
    "stronghold"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_adProvider", 
    "_buildData", 
    "_condition", 
    "build", 
    "supportAdvanced"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder.supportAdvanced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AdvancedHeaderMoneyAndXpBuilder__btnType", 
    "_AdvancedHeaderMoneyAndXpBuilder__hideActionBlock", 
    "_buildData"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.AdvancedDataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _advanced, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.CURRENCIES_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildData", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.SimpleBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_check"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.ConditionBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder._check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needItemsType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DogTagInfoTooltip__descriptionPadding", 
    "_DogTagInfoTooltip__imageNegativeHeight", 
    "_DogTagInfoTooltip__imagePaddingBottom", 
    "_DogTagInfoTooltip__imagePaddingTop", 
    "_DogTagInfoTooltip__levelPadding", 
    "_DogTagInfoTooltip__titlePadding", 
    "_packBlocks", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip._packBlocks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HeaderMoneyAndXpBuilder__btnType", 
    "_HeaderMoneyAndXpBuilder__hideActionBlock", 
    "_buildData"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _advanced, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needItemsType, selectedExchangeAmount, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.builders.DataBuilder"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatType, advanced_, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleFilterTooltip__gatherData", 
    "_VehicleFilterTooltip__getParagraphNameBlock", 
    "_VehicleFilterTooltip__hasBody", 
    "_VehicleFilterTooltip__packLevelBlock", 
    "_VehicleFilterTooltip__packNationsListBlock", 
    "_VehicleFilterTooltip__packSearchNameVehicle", 
    "_VehicleFilterTooltip__packSpecialTypeBlock", 
    "_VehicleFilterTooltip__packTypesListBlock", 
    "_packBlocks", 
    "_packBodyBlock", 
    "_packCounterBlock", 
    "_packHeaderBlock", 
    "_packHiddenBlock", 
    "_packSearchNameVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__gatherData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankCarousel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__getParagraphNameBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__hasBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packLevelBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packNationsListBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packSpecialTypeBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packTypesListBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packBodyBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packCounterBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packHeaderBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packHiddenBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip"
}

### gui.Scaleform.daapi.view.tooltips.common_builders.getTooltipBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.tooltips.common_builders - **IMPORTS** -> gui.shared.tooltips.stronghold (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedDataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedHeaderMoneyAndXpBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder - **INHERITS** -> gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.TooltipWindowBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder - **INHERITS** -> gui.shared.tooltips.builders.ConditionBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.DefaultFormatBuilder._check (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packBodyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__getParagraphNameBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packHiddenBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packCounterBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packLevelBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packTypesListBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packNationsListBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__gatherData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__packSpecialTypeBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._VehicleFilterTooltip__hasBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.VehicleFilterTooltip._packHeaderBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders - **IMPORTS** -> gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.DiscountInfoTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder - **INHERITS** -> gui.shared.tooltips.builders.DataBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.HeaderMoneyAndXpBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.LimitedDiscountInfoTooltipContentWindowData.getDisplayableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders - **IMPORTS** -> gui.shared.tooltips.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder - **INHERITS** -> gui.shared.tooltips.builders.SimpleBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.DataBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.DogTagInfoTooltip._packBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder - **INHERITS** -> gui.shared.tooltips.builders.AdvancedBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder.build (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.tooltips.common_builders.AdvancedDataBuilder.supportAdvanced (Runtime class dictionary)
- gui.Scaleform.daapi.view.tooltips.common_builders - **IMPORTS** -> gui.shared.tooltips.advanced (Runtime module namespace reference)
- gui.Scaleform.daapi.view.tooltips.common_builders.CURRENCIES_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)