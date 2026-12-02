# gui.shared.tooltips.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.tooltips.vehicle
- **Objects:** 350
- **Updated:** 2026-12-02 11:17:20

## Objects

### gui.shared.tooltips.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/tooltips/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 135, 
  "attribute_names": [
    "AdditionalStatsBlockConstructor", 
    "BLOCKS_TOOLTIP_TYPES", 
    "BaseVehicleAdvancedParametersTooltipData", 
    "BaseVehicleAdvancedParamsTooltipView", 
    "BaseVehicleParametersTooltipData", 
    "BaseVehicleParamsTooltipView", 
    "BlocksTooltipData", 
    "CURRENCY_SETTINGS", 
    "ClanLockAdditionalStatsBlockConstructor", 
    "CommonStatsBlockConstructor", 
    "CrewTypes", 
    "CrystalBlockConstructor", 
    "Currency", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DecoratedTooltipWindow", 
    "DefaultCrewMemberTooltipData", 
    "ExtendedVehicleInfoTooltipData", 
    "FreeXpReserveBlockConstructor", 
    "FrontlineRentBlockConstructor", 
    "GUI_ITEM_ECONOMY_CODE", 
    "HeaderBlockConstructor", 
    "ICON_TEXT_FRAMES", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestBonusController", 
    "ISettingsCore", 
    "ITEM_TYPES", 
    "ITradeInController", 
    "IWotPlusController", 
    "ItemPrice", 
    "LockAdditionalStatsBlockConstructor", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MENU", 
    "NODE_STATE_FLAGS", 
    "NO_TANKMAN", 
    "ORDERED_ROLES", 
    "PARAM_STATE", 
    "PriceBlockConstructor", 
    "R", 
    "RELATIVE_PARAMS", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "RES_ICONS", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "RentLeftFormatter", 
    "RentalInfoProvider", 
    "RoamingLockAdditionalStatsBlockConstructor", 
    "RotationLockAdditionalStatsBlockConstructor", 
    "SHOT_DISPERSION_ANGLE", 
    "SimpleFormattedStatusBlockConstructor", 
    "SimplifiedBarVO", 
    "SimplifiedStatsBlockConstructor", 
    "StatusBlockConstructor", 
    "TOOLTIPS", 
    "TOOLTIP_TYPE", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TWIN_GUN_RELOAD_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "Tankman", 
    "TelecomBlockConstructor", 
    "ToolTipBaseData", 
    "UnlockProps", 
    "VEHICLE_CLASS_NAME", 
    "Vehicle", 
    "VehicleAdditionalItems", 
    "VehicleAdvancedParametersTooltipData", 
    "VehicleAdvancedParamsTooltipView", 
    "VehicleAnnouncementParametersTooltipData", 
    "VehicleAvgParameterTooltipData", 
    "VehicleAvgParamsTooltipView", 
    "VehicleInfoTooltipData", 
    "VehiclePreviewCrewMemberTooltipData", 
    "VehicleStatusTooltipData", 
    "VehicleTooltipBlockConstructor", 
    "VehicleTradeInPriceTooltipData", 
    "VehicleTradeInTooltipData", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_TIME", 
    "WotPlusBlockConstructor", 
    "WotPlusState", 
    "_ARTEFACT_TYPES", 
    "_BATTLE_BOOSTER", 
    "_CREW_TOOLTIP_PARAMS", 
    "_EQUIPMENT", 
    "_EXTRA_BONUS_TYPE", 
    "_HIDE_STATUS", 
    "_IS_SENIORITY", 
    "_OPTION_DEVICE", 
    "_PERK_BONUS_TYPE", 
    "_ROLE_BONUS_TYPE", 
    "_SHORTEN_TOOLTIP_CASES", 
    "_SKILL_BONUS_TYPE", 
    "_TOOLTIP_ANNOUNCEMENT_MAX_WIDTH", 
    "_TOOLTIP_MAX_WIDTH", 
    "_TOOLTIP_MIN_WIDTH", 
    "_getNeedValue", 
    "_logger", 
    "_makeModuleFitTooltipError", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "formatters", 
    "getBattlesLeft", 
    "getComplexStatus", 
    "getItemPricesVO", 
    "getItemRestorePricesVO", 
    "getItemSellPricesVO", 
    "getItemUnlockPricesVO", 
    "getMinRentItemPrice", 
    "getRoleUserName", 
    "getTimeLeftInfo", 
    "getTypeBigIconPath", 
    "getUnlockPrice", 
    "i18n", 
    "int2roman", 
    "isFreeXpReserveLimitReached", 
    "logging", 
    "makeCompoundPriceBlock", 
    "makeHtmlString", 
    "moneyWithIcon", 
    "param_formatter", 
    "params_helper", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.CrewTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.NODE_STATE_FLAGS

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

**Additional Topics:** User Interface, Vehicles, XML and Game Configuration

### gui.shared.tooltips.vehicle.PriceBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.PriceBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.PriceBlockConstructor"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.tooltips.vehicle.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.RES_ICONS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, Events and Handlers, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.vehicle.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.buildToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.context

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.getDisplayableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.ToolTipBaseData.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.ToolTipBaseData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.tooltips.vehicle.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Clans and Team Play, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Statistics and Analytics, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Turrets and Guns, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

### gui.shared.tooltips.vehicle.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Clans and Team Play, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.tooltips.vehicle.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.vehicle.Vehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_AVG_TO_RANGE_PARAMETER_NAME", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData._packBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role, tankmanID, slotIdx, name, vehicleName, icon, description, skillsItems, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData"
}

**Additional Topics:** User Interface, Crew and Skills, Hangar and Garage, Vehicles

### gui.shared.tooltips.vehicle._SKILL_BONUS_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

skill

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.tooltips.vehicle.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.tooltips.vehicle.chain"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.getUnlockPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.tooltips.vehicle.isFreeXpReserveLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.shared.tooltips.vehicle.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIPS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.NODE_STATE_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAvgParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.chain - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.chain.from_iterable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.chain - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.chain.next (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RES_ICONS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ToolTipBaseData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ToolTipBaseData.app (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ToolTipBaseData.getType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ToolTipBaseData.buildToolTip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ToolTipBaseData.context (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ToolTipBaseData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ToolTipBaseData.isDynamic (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.PriceBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.PriceBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.PriceBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAnnouncementParametersTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CrewTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehiclePreviewCrewMemberTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.radio (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.consumables (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.settings (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.gun (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.tags (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.chassis (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._compare (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.canSell (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.turret (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.lock (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.type (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.engine (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isScout (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.crew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRented (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.name (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.level (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.health (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.invID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.modules (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.outfits (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.xp (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.shells (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isElite (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.modelState (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.role (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.icon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.userName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Vehicle - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.tooltips.vehicle.WotPlusState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.vehicle.WotPlusState - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.WotPlusState._member_type_ (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **INHERITS** -> gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.iconRank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.role (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.nationID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skinID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.roles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.invID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.ROLES (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isInTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.descriptor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getKpi (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.icon (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman._compare (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.isFemale (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Tankman - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.tooltips.vehicle.CrystalBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CrystalBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CrystalBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters (Runtime class dictionary)
- gui.shared.tooltips.vehicle.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.ICON_TEXT_FRAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleAdvancedParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillActiveVehicleParamItem (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getTooltipGroupingForBonus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._VehicleAdvancedParamsTooltipView__getBonusIcon (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillFootNotes (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._fillBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.SimplifiedStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **INHERITS** -> gui.impl.lobby.crew.tooltips.vehicle_params_tooltip_view.BaseVehicleParamsTooltipView (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._BaseVehicleAdvancedParamsTooltipView__getTitleStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getShotDispersionAngleDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._getAutoReloadTimeExtendedDescription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParamsTooltipView._hasExtendedInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.StatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getVehicleStatus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.StatusBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.StatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.StatusBlockConstructor._StatusBlockConstructor__getTechTreeVehicleStatus (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleTradeInPriceTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ILobbyContext - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.FrontlineRentBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAvgParameterTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.init (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ISettingsCore.options (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ISettingsCore - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData._getCrewIconBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData._VehicleInfoTooltipData__createStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleInfoTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ExtendedVehicleInfoTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdvancedParametersTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.header_level (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.nations (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.tank_params (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.contextmenu (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.tankmen (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.denunciation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.datetime_months (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.classesShort (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.levels_roman (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.levels (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.tooltips.vehicle.MENU - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ItemPrice.price (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ItemPrice - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleTradeInTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTradeInTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleTradeInTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.SimplifiedBarVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.tooltips.vehicle - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RoamingLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.StatusBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.SimpleFormattedStatusBlockConstructor._getHeaderFormatter (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._onLoading (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.viewModel (Runtime property descriptor)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._formatValueText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView._fillModel (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.BaseVehicleParamsTooltipView.vehicle (Runtime property descriptor)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **INHERITS** -> gui.shared.gui_items.fitting_item.RentalInfoProvider (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.getLastCycleRentInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider._getSeasonExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider._getLastFutureCycleRentInfo (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.canRentRenewForSeason (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.getExpiryState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.getRentalPeriodInCycles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.getTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RentalInfoProvider - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RentalInfoProvider.getActiveSeasonRent (Runtime class dictionary)
- gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.FreeXpReserveBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getConfig (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITradeInController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.shared.tooltips.vehicle.TOOLTIP_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TelecomBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.TelecomBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.TelecomBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.tooltips.vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor._makeLockHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.HeaderBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.HeaderBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.HeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BLOCKS_TOOLTIP_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleStatusTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleStatusTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleStatusTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ClanLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.VehicleAdditionalItems - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.VehicleAdditionalItems - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.VehicleAdditionalItems.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor._makeStatBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.AdditionalStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IRestBonusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.tooltips.vehicle.ITEM_TYPES - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.tooltips.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IItemsCache - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.shared.tooltips.vehicle.UnlockProps - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.shared.tooltips.vehicle.UnlockProps - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.UnlockProps.makeTuple (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData - **INHERITS** -> gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.DefaultCrewMemberTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getState (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getTier (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.shared.tooltips.vehicle.IWotPlusController - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.shared.tooltips.vehicle.DecoratedTooltipWindow - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.shared.tooltips.vehicle - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BlocksTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.tooltips.vehicle.Currency - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.Currency.convertExternal (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData - **INHERITS** -> gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.readyForAdvanced (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData.getTooltipView (Runtime class dictionary)
- gui.shared.tooltips.vehicle.WotPlusBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.WotPlusBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.WotPlusBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.LockAdditionalStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockHeader (Runtime class dictionary)
- gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.RotationLockAdditionalStatsBlockConstructor._makeLockText (Runtime class dictionary)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData - **INHERITS** -> gui.shared.tooltips.vehicle.BaseVehicleParametersTooltipData (Runtime class __bases__)
- gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData - **DECLARES_METHOD** -> gui.shared.tooltips.vehicle.BaseVehicleAdvancedParametersTooltipData.getTooltipView (Runtime class dictionary)